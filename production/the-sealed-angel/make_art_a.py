#!/usr/bin/env python3
"""The Sealed Angel, painter A: 16 pictures (chapters 1-5)."""
from artlib import *
from scenery import *
from heroes import *

GOLD2 = "#e3b955"


# ================================================================ helpers of this module
def dark(o=.35, col="#0a0608"): return rect(0, 0, W, H, col, 0, op(o))


def logwall(fy=640, col="#5a3c28", seed=3, floor=("#3a281c", "#150d0a")):
    """Timber wall of an izba: horizontal logs, a floor from fy down."""
    b = rect(0, 0, W, fy, col)
    r = R(seed)
    for i, y in enumerate(range(0, fy, 64)):
        b += rect(0, y, W, 8, "#00000038") + rect(0, y + 8, W, 5, "#ffffff10")
        for _ in range(3):
            x = r.uniform(0, W)
            b += path(f"M{x:.0f} {y+30} q30 -6 60 0", "none", "#00000030", 3)
    b += rect(0, fy - 20, W, 20, "#00000030")
    b += vgrad(0, fy, W, H - fy, floor[0], floor[1])
    b += "".join(line(0, fy + k * 46, W, fy + k * 46, "#000", 2, op(.25)) for k in range(1, 6))
    return b


def lampada(x, y, s=1.0, ch=300):
    """A hanging red icon-lamp on a chain, with its glow; y = the bowl."""
    return glow(x, y - 10 * s, 170 * s, "#ff9a50", .55) + line(x, y - ch, x, y - 22 * s, "#3a2a1c", 3) + \
        g(path("M-18 -16 L18 -16 L12 14 L-12 14 Z", "#b83a2c") + ell(0, -16, 18, 5, "#e8604a") + path("M0 -48 C9 -34 5 -24 0 -22 C-5 -24 -8 -34 0 -48 Z", "#ffd860"), x, y, s)


def vigil_lamp(x, y, s=1.0):
    """A small standing lamp (red glass) on a shelf or table; y = the shelf."""
    return glow(x, y - 30 * s, 110 * s, "#ff9a50", .5) + g(rect(-12, -26, 24, 26, "#a8302a", 5) + ell(0, -26, 12, 4, "#e05a44") + path("M0 -52 C8 -40 4 -32 0 -29 C-4 -32 -7 -40 0 -52 Z", "#ffd860"), x, y, s)


def angel_icon(x, y, w, h=None, lit=1.0):
    """The sealed Angel icon: gold ground, fair curls, white wings with azure undersides, a cross in the right hand (left of the picture), a flaming sword in the left.
    (x, y) = top-left; w = width; board ratio 100:136."""
    s = w / 100.0
    b = rect(-4, -4, 108, 144, "#4a2418", 3) + rect(0, 0, 100, 136, "#c99a3a") + rect(5, 5, 90, 126, "#e5bd58") + rect(5, 5, 90, 126, "none", e='stroke="#9a2a24" stroke-width="3"')
    b += ell(50, 70, 44, 58, "#f0cf72", op(.6))
    # wings: azure undersides then white
    b += path("M50 62 C30 30 6 24 6 24 C10 60 14 84 30 98 Z", "#3f7fb4") + path("M50 62 C70 30 94 24 94 24 C90 60 86 84 70 98 Z", "#3f7fb4")
    b += path("M50 58 C34 36 14 30 12 30 C16 56 22 74 36 86 Z", "#f6f3ea") + path("M50 58 C66 36 86 30 88 30 C84 56 78 74 64 86 Z", "#f6f3ea")
    b += "".join(path(f"M{50-k*7} {64-k*3} q-8 -14 -{18} -20", "none", "#cfd6e0", 1.2) + path(f"M{50+k*7} {64-k*3} q8 -14 18 -20", "none", "#cfd6e0", 1.2) for k in (1, 2, 3))
    # robe and body
    b += path("M36 128 L40 72 C40 62 60 62 60 72 L64 128 Z", "#b8362e") + path("M42 80 L58 80 L61 128 L39 128 Z", "#2f5f7a", e=op(.55)) + path("M50 64 L50 128", "none", "#e5bd58", 1.4)
    b += path("M40 74 L30 100 L36 102 L44 84 Z", "#b8362e") + path("M60 74 L72 96 L66 100 L56 84 Z", "#b8362e")
    # cross (viewer's left) and flaming sword (viewer's right)
    b += rect(26.5, 76, 3, 30, "#7a2a20") + rect(21, 84, 14, 3, "#7a2a20") + circ(31, 100, 3, SKIN)
    b += path("M68 104 L82 40 L86 42 L72 106 Z", "#ff8a2a") + path("M72 100 L82 46 L84 47 L74 102 Z", "#ffe070") + rect(64, 100, 12, 4, "#7a2a20") + circ(70, 100, 3, SKIN)
    b += path("M82 40 C78 28 86 30 88 20 C92 32 90 38 86 42 Z", "#ff9a30")
    # head, halo, curls
    b += circ(50, 44, 17, "#c99a3a") + circ(50, 44, 14.5, "#f6dc7a")
    for a in range(0, 360, 40):
        b += circ(50 + 11 * math.cos(math.radians(a)), 44 + 11 * math.sin(math.radians(a)), 4.6, "#b8782e")
    b += ell(50, 45, 8.5, 10.5, "#f1cdb0") + circ(46.5, 44, 1.1, "#3a2418") + circ(53.5, 44, 1.1, "#3a2418") + path("M47 51 q3 2 6 0", "none", "#a6502a", 1)
    b += rect(45, 54, 10, 8, "#f1cdb0")
    out = g(b, x, y, s)
    return out


def virgin_icon(x, y, w):
    """The Mother of God praying in a garden: cypresses and olives bowing to her, gold sky."""
    s = w / 100.0
    b = rect(-4, -4, 108, 144, "#4a2418", 3) + rect(0, 0, 100, 136, "#c99a3a") + rect(5, 5, 90, 126, "#e5bd58") + rect(5, 5, 90, 126, "none", e='stroke="#9a2a24" stroke-width="3"')
    b += path("M5 98 C30 88 70 88 95 98 L95 131 L5 131 Z", "#5a7a48") + path("M5 112 C30 104 70 104 95 112 L95 131 L5 131 Z", "#46633a")
    b += path("M16 100 C10 70 18 40 40 22", "none", "#2f5a3a", 9) + path("M84 100 C90 70 82 40 60 22", "none", "#2f5a3a", 9)
    b += path("M24 102 C22 80 30 62 44 50", "none", "#46744a", 6) + path("M76 102 C78 80 70 62 56 50", "none", "#46744a", 6)
    b += path("M44 130 L40 86 C40 72 60 72 60 86 L56 130 Z", "#8a2a2c") + path("M40 86 C38 60 62 60 60 86 C58 72 42 72 40 86 Z", "#2f4f8a")
    b += path("M40 92 L32 74 L36 72 L44 86 Z", "#8a2a2c") + path("M60 92 L68 74 L64 72 L56 86 Z", "#8a2a2c") + circ(33, 72, 3, SKIN) + circ(67, 72, 3, SKIN)
    b += circ(50, 52, 13, "#c99a3a") + circ(50, 52, 11, "#f6dc7a") + path("M40 50 C40 40 60 40 60 50 L60 62 C56 56 44 56 40 62 Z", "#2f4f8a") + ell(50, 53, 6.5, 8, "#f1cdb0")
    b += circ(47.5, 52, .9, "#3a2418") + circ(52.5, 52, .9, "#3a2418") + path("M47 57 q3 2 6 0", "none", "#a6502a", 1)
    b += ell(14, 40, 3, 2, "#e5bd58") + ell(86, 40, 3, 2, "#e5bd58")
    return g(b, x, y, s)


def shelf(x, y, w, towel=True):
    """An icon shelf with an embroidered towel; (x, y) = the shelf board top, left end."""
    b = rect(x, y, w, 16, "#3a2616") + rect(x + 10, y + 16, 16, 24, "#2e1c10") + rect(x + w - 26, y + 16, 16, 24, "#2e1c10")
    if towel:
        b += path(f"M{x+w*.2:.0f} {y-6} L{x+w*.2+30:.0f} {y-6} L{x+w*.2+36:.0f} {y+150} L{x+w*.2-6:.0f} {y+150} Z", "#efe6d2") + rect(x + w * .2 - 6, y + 130, 42, 8, "#b83a2c")
    return b


def stove(x, y, w=420, h=420, col="#d8cfb8"):
    """A big whitewashed Russian stove, (x, y) = top-left; its mouth is dark."""
    return rect(x, y, w, h, col) + rect(x, y, w, 20, "#c4baa0") + path(f"M{x+w*.12:.0f} {y+h} L{x+w*.12:.0f} {y+h*.62:.0f} Q{x+w*.3:.0f} {y+h*.46:.0f} {x+w*.48:.0f} {y+h*.62:.0f} L{x+w*.48:.0f} {y+h} Z", "#1a1010") + \
        glow(x + w * .3, y + h * .8, w * .22, "#ff8a30", .35) + rect(x, y + h - 20, w, 20, "#00000030") + "".join(path(f"M{x+w*(.6+.1*i):.0f} {y+90} l0 20", "none", "#00000018", 3) for i in range(4))


def sleeper(x, y, w=170, coat="#6a5a48", face=True, flip=1, tone="#e4b89a"):
    """A person lying on his side at feet-line y; w = length."""
    b = ell(0, -20, w / 2, 24, coat) + ell(-w * .1, -30, w * .3, 14, "#ffffff", op(.07))
    if face:
        b += circ(w / 2 - 6, -26, 17, tone) + path(f"M{w/2-24} -34 C{w/2-20} -50 {w/2+10} -48 {w/2+10} -34 Z", "#4a3a2c")
    b += ell(-w / 2 + 6, -8, 22, 10, "#2a2018")
    return g(b, x, y, 1, flip)


def win_snow(x, y, w, h, seed=11):
    r = R(seed)
    return "".join(circ(r.uniform(x + 4, x + w - 4), r.uniform(y + 4, y + h - 4), r.uniform(2, 5), "#ffffff", op(f"{r.uniform(.5, 1):.2f}")) for _ in range(40))


def steam(seed, y0, y1, n=7, o=.1):
    r = R(seed)
    return "".join(ell(r.uniform(100, W - 100), r.uniform(y0, y1), r.uniform(120, 260), r.uniform(26, 60), "#e8e0d4", op(f"{o:.2f}")) for _ in range(n))


def church(x, y, s=1.0, wall_="#f2ece0", dome="#d9a93c"):
    """A white church with a gold onion dome and a bell-tower; y = the ground."""
    b = rect(-60, -110, 120, 110, wall_) + rect(-60, -110, 120, 8, "#d6ccb6") + path("M-62 -108 L0 -150 L62 -108 Z", "#7a8a6a") + rect(-14, -190, 28, 44, wall_)
    b += path("M-24 -186 C-24 -226 24 -226 24 -186 C14 -190 -14 -190 -24 -186 Z", dome) + path("M0 -226 L0 -262 M-8 -250 L8 -250", "none", dome, 3)
    b += rect(-8, -86, 16, 40, "#5a6a82") + rect(-44, -86, 12, 30, "#5a6a82") + rect(32, -86, 12, 30, "#5a6a82")
    b += rect(66, -170, 34, 170, wall_) + path("M64 -168 L83 -208 L102 -168 Z", dome) + rect(76, -158, 14, 26, "#5a6a82")
    return g(b, x, y, s)


def poplar(x, base, h, col="#3a5a3a", seed=1):
    r = R(seed)
    return rect(x - 4, base - h * .14, 8, h * .14, "#3a2a1c") + ell(x, base - h * .58, h * .1, h * .45, col) + ell(x + r.uniform(-4, 4), base - h * .62, h * .06, h * .36, "#4a6a42", op(.7))


def lectern(x, y, s=1.0):
    return g(path("M-50 -120 L50 -120 L58 -100 L-58 -100 Z", "#5a3a22") + rect(-40, -100, 80, 14, "#4a2e1a") + rect(-8, -86, 16, 86, "#4a2e1a") + rect(-42, -10, 84, 10, "#3a2216"), x, y, s)


def pier(x, wy, w=170, top=380, col="#8a8a86"):
    """A granite bridge pier rising from the waterline wy; top = y of its top."""
    b = path(f"M{x-w/2} {wy} L{x-w/2+10} {top} L{x+w/2-10} {top} L{x+w/2} {wy} Z", col)
    for yy in range(int(top) + 34, int(wy), 34):
        b += line(x - w / 2 + 6, yy, x + w / 2 - 6, yy, "#00000028", 3)
    b += rect(x - w / 2 + 2, top - 14, w - 4, 16, "#a0a09a") + path(f"M{x+w*.08:.0f} {top} L{x+w*.08:.0f} {wy}", "none", "#00000020", 40)
    return b


def chain_span(x0, y0, x1, y1, sag=60, w=14):
    mx = (x0 + x1) / 2
    d = f"M{x0} {y0} Q{mx} {max(y0,y1)+sag*2} {x1} {y1}"
    return path(d, "none", "#2a2a30", w) + path(d, "none", "#6a6a72", 3, 'stroke-dasharray="3 22"') + path(d, "none", "#9a9aa2", w * .3, 'stroke-dasharray="10 24"')


def anvil(x, y, s=1.0):
    return g(rect(-60, -50, 120, 28, "#2a2a30") + path("M-60 -50 L-100 -44 L-60 -36 Z", "#2a2a30") + rect(-28, -22, 56, 22, "#2a2a30") + rect(-40, 0, 80, 14, "#4a3424") + rect(-62, -54, 124, 5, "#6a6a72"), x, y, s)


def forge(x, y, s=1.0):
    b = rect(-90, -110, 180, 110, "#4a4642") + rect(-60, -86, 120, 40, "#1a1210") + glow(0, -66, 100, "#ff7a30", .8) + rect(-50, -76, 100, 20, "#ff8a30", 0, op(.8)) + rect(-30, -70, 60, 10, "#ffd870") + path("M90 -90 L150 -60 L150 -34", "none", "#3a2a22", 10)
    return g(b, x, y, s)


def logs_stack(x, y, w=240, n=3, s=1.0):
    return "".join(ell(x + i * 36 + (j % 2) * 18, y - j * 28, 22, 14, "#8a6a42") + circ(x + i * 36 + (j % 2) * 18, y - j * 28, 8, "#c9a46a") for j in range(n) for i in range(int(w / 36) - j % 2))


def tea_set(x, y, s=1.0):
    return cup(x - 40 * s, y, s) + cup(x + 40 * s, y + 4, s)


def lorgnette(x, y, s=1.0):
    return g(circ(0, 0, 12, "none", 'stroke="#c79a4a" stroke-width="3"') + circ(0, 0, 10, "#cfe0ea", op(.4)) + line(-12, 0, -50, 40, "#c79a4a", 3), x, y, s)


def purse(x, y, s=1.0):
    return g(path("M-14 0 C-18 -20 18 -20 14 0 C14 12 -14 12 -14 0 Z", "#3a2a2a") + path("M-8 -12 L8 -12", "none", GOLD, 3) + circ(0, -4, 3, GOLD), x, y, s)


def doorway(x, y, w, h, inner="#1c1418"):
    return rect(x - w / 2 - 16, y - h - 16, w + 32, h + 16, "#2a1a14") + rect(x - w / 2, y - h, w, h, inner)


def parlour(tea=False):
    """A fashionable drawing-room of the 1860s: striped wallpaper, a tall window with curtains, a carpet."""
    b = wall("#8a6a5a", "#a07e6a", "#4a2a24", 640)
    b += rect(0, 540, W, 100, "#6a4a42") + rect(0, 530, W, 10, "#e8d8c0")
    return b


def table_round(x, y, w, cloth="#efe6d2"):
    return table(x, y, w, 190, cloth)


def sleigh_snow(): return ""


# ================================================================ pictures
def c01_inn_snowstorm():
    b = logwall(640, "#4a3022", 4)
    # window in the back with a snowstorm outside
    b += rect(560, 150, 220, 170, "#2a1a14") + vgrad(572, 162, 196, 146, "#aab6c6", "#e4e8ee") + win_snow(572, 162, 196, 146)
    b = b  # snow below is drawn clipped by window frame bars
    b += line(670, 162, 670, 308, "#2a1a14", 8) + line(572, 235, 768, 235, "#2a1a14", 8)
    # sleeping platform (polati) at the left, with sleepers
    b += rect(0, 330, 520, 22, "#3a2616") + rect(0, 350, 520, 8, "#00000040") + rect(480, 350, 22, 300, "#2e1c10")
    for i, (px, c) in enumerate(((70, "#7a5a40"), (230, "#5a6a70"), (380, "#8a6a52"))):
        b += sleeper(px + 80, 332, 150, c, True, 1)
    b += rect(0, 300, 40, 40, "#6a4a38")
    # stove at right with people on it
    b += stove(1130, 270, 470, 380) + sleeper(1330, 276, 220, "#6a4a38", True, -1) + sleeper(1520, 276, 190, "#8a7a6a", True, 1) + ell(1210, 250, 70, 26, "#a05a3a") + path("M1500 300 l8 70 M1470 300 l8 70", "none", "#2a2018", 14)
    # icon shelf with lamp and the key
    b += shelf(850, 190, 250) + angel_icon(900, 50, 76) + virgin_icon(992, 70, 70) + vigil_lamp(1042, 190, .9) 
    b += path("M860 210 l0 56", "none", "#3a2a1c", 3) + rect(852, 266, 16, 5, "#c0b070") + circ(860, 276, 9, "none", 'stroke="#c0b070" stroke-width="4"')
    # benches with guests
    b += rect(40, 600, 400, 18, "#3a2616") + rect(60, 616, 14, 40, "#2e1c10") + rect(400, 616, 14, 40, "#2e1c10")
    b += man(230, 620, 1.35, 1, coat="#6a5a4a", beard=("#3a2c20", 50), sit=True, seat=None, arm=[(30, 70), (60, 94)]) + man(380, 620, 1.3, -1, coat="#5a4a52", sit=True, hair="#2a2018")
    b += table(700, 640, 280, 170, "#6a4a30") + candle(700, 628, 1.2) + man(560, 760, 1.25, 1, coat="#7a5a3a", beard=("#4a3a2a", 50), sit=True, seat=None, hat=None) + man(850, 760, 1.25, -1, coat="#4a4a5a", hair="#2a2018", moust="#2a2018", sit=True)
    # guests on the floor
    b += sleeper(560, 860, 220, "#4a4a58", True, 1) + sleeper(1000, 840, 210, "#6a4a3a", True, -1) + sleeper(1330, 880, 240, "#5a5a4a", True, 1) + sleeper(180, 868, 200, "#8a7a5a", True, 1)
    # innkeeper throwing off sheepskin, hanging key
    b += innkeeper(830, 770, 1.25, 1, arm=[(26, -40), (46, -106)], arm2=[(-30, 60), (-50, 110)])
    # steam, gloom and lamp light
    b += steam(5, 420, 560, 5, .06) + dark(.26) + glow(1000, 200, 420, "#ff9a50", .35) + glow(700, 300, 300, "#9ab0d0", .12)
    return svg(b)


def c01_bearskin_and_redhead():
    b = logwall(660, "#42291c", 6)
    # upper bench, the stove behind, tallow candle light
    b += stove(1000, 150, 600, 520, "#cfc4aa") + rect(0, 480, 1000, 24, "#3a2616") + rect(0, 504, 1000, 10, "#00000040")
    b += rect(880, 500, 26, 160, "#2e1c10") + rect(60, 504, 26, 156, "#2e1c10")
    # innkeeper on the stove turned away
    b += ell(1300, 150, 190, 44, "#7a5a3a") + ell(1380, 130, 130, 50, "#8a6a44") + circ(1190, 128, 28, "#1c1612") + rect(1180, 140, 60, 26, "#3a2616")
    # the traveller in the bearskin sits up indignantly on the bench; a lady-of-the-night drunk sleepers
    b += traveller(430, 560, 1.5, 1, sit=True, coat="#6a4a34", arm=[(50, 30), (76, 10)], arm2=[(-30, 60), (-60, 100)], cloak="#5a3e2a")
    b += sleeper(170, 500, 200, "#6a6a70", True, 1)
    # the red-haired man from the far corner turns toward the gentleman
    b += storyteller(800, 500, 1.35, -1, arm=[(-10, 50), (-30, 90)])
    # darkness, tallow-dip light
    b += rect(560, 300, 130, 16, "#3a2616") + candle(620, 300, 1.8)
    b += dark(.22) + glow(620, 300, 520, "#ffb860", .3)
    b += sleeper(1100, 880, 260, "#4a4a58", True, 1) + sleeper(400, 860, 220, "#5a4a3a", True, -1)
    return svg(b)


def c02_artel_and_its_faith():
    b = sky("day") + clouds(3, 6, 70, 260) + hill(520, "#b6bd80", 3, 24) + hill(570, "#a0a860", 7, 20)
    b += ground(610, "#a0a05a", "#6a7a40", 4, "#7a8a48") + road(900, 580, "#c9b48a", 800, 1250, 280)
    b += tree(1380, 640, 320, seed=5) + tree(160, 650, 270, seed=2)
    b += mist(590, 40, "#e8d8b0", .5)
    # a dusty column: the cart behind, Luka at the head, Mark and masons
    b += cart(330, 740, 1.1, 1) + ox(560, 760, 1.0, -1, "#6a5848") if False else ""
    b += cart(1020, 660, .75, -1) + horse(1200, 660, .6, -1, "#7a5a3a")
    mas = [(320, "#b8b0a0", "#5a4630"), (200, "#a8a090", "#3a2e24"), (470, "#c4b8a0", "#6a5a44"), (600, "#9a9488", "#2a2420")]
    for i, (px, c, h) in enumerate(mas):
        b += mason(px, 720 + (i % 2) * 14, .75, -1, coat=c, hair=h)
    b += mark(720, 780, .95, -1, arm=[(10, 70), (-4, 120)]) + mikhailitsa(900, 740, .9, -1)
    b += luka(1080, 840, 1.1, -1, arm=[(20, 20), (80, 30)]) + rect(1124, 480, 6, 340, "#5a3a22")
    b += ell(500, 880, 380, 24, "#d6c298", op(.5)) + "".join(ell(300 + k * 130, 760 + (k % 3) * 40, 70, 20, "#d6c298", op(.35)) for k in range(7))
    return svg(b)


def c02_the_two_icons():
    b = logwall(660, "#40281a", 8)
    b += rect(0, 0, W, 260, "#00000030")
    # a deep shelf corner with two icons, lamps hanging
    b += shelf(250, 560, 1100, False) + rect(240, 90, 1120, 16, "#2e1c10")
    b += rect(520, 120, 560, 460, "#2a1810", 0, op(.5))
    b += virgin_icon(380, 200, 250) + angel_icon(900, 190, 270)
    b += "".join(rect(x, 150, 190, 8, "#efe6d2") + rect(x, 156, 190, 5, "#b83a2c") for x in (700,)) if False else ""
    b += lampada(480, 520, 1.4, 400) + lampada(1040, 520, 1.4, 400) + vigil_lamp(760, 560, 1.3)
    b += glow(760, 350, 600, "#ff9a50", .3)
    # a worshipper silhouette praying in the foreground
    b += luka(250, 860, 1.5, 1, arm=[(30, 20), (60, 30)], arm2=[(-10, 50), (30, 56)]) + rug(900, 840, 560, "#5a2a28")
    b += dark(.3)
    return svg(b)


def c02_the_two_chosen_icons():
    b = logwall(560, "#3a2418", 12)
    b += rect(0, 560, W, 340, "#2a1a14")
    # close view of table with icons
    b += rect(120, 600, 1360, 90, "#3a2a1c") + rect(120, 600, 1360, 14, "#6a4a2c") + rect(140, 690, 1320, 210, "#2e1e14")
    b += rect(150, 580, 1300, 22, "#efe6d2") + rect(150, 590, 1300, 10, "#b83a2c")
    b += virgin_icon(280, 150, 440) + angel_icon(880, 130, 440) + rect(790, 220, 20, 400, "#efe6d2", 0, op(.0))
    b += vigil_lamp(806, 590, 2.2) + glow(800, 500, 700, "#ff9a50", .3)
    b += candle(180, 596, 1.8) + candle(1430, 596, 1.8)
    b += path("M330 596 q-30 20 -10 40 M1330 596 q30 20 10 40", "none", "#00000020", 6)
    b += mikhailitsa(1380, 900, 1.4, -1, arm=[(0, 40), (-30, 90)]) if False else ""
    b += dark(.25) + glow(800, 400, 900, "#ffb870", .18)
    return svg(b)


def c02_artel_on_the_march():
    b = sky("day") + clouds(5, 7, 60, 240) + hill(430, "#8aaa6a", 5, 22) + hill(500, "#78a05a", 8, 26)
    b += ground(560, "#82a85a", "#4e7040", 9, "#5a8444") + path("M300 900 C600 700 1000 620 1500 560 L1520 580 C1100 650 760 760 560 900 Z", "#b9a278")
    # shepherd with flock far away
    b += "".join(ell(1190 + k * 40, 520 + (k % 2) * 12, 22, 12, "#f2ece0") + circ(1204 + k * 40, 516 + (k % 2) * 12, 6, "#3a2c24") for k in range(6)) + man(1130, 540, .26, 1, coat="#8a7a5a", hat="kerchief")
    b += tree(1450, 560, 200, seed=4) + tree(90, 600, 220, seed=3)
    b += tufts(2, 600, 880, 50, "#4a6a34")
    for i, (px, c) in enumerate(((190, "#b8b0a0"), (310, "#a8a090"), (420, "#c4b8a0"), (520, "#9a9488"))):
        b += mason(px, 800 + (i % 2) * 20, .9, 1, coat=c, hair=("#5a4630", "#2a2420", "#7a6a50", "#3a2e24")[i])
    b += cart(740, 740, 1.15, 1) + ox(900, 750, 1.0, 1)
    b += mikhailitsa(720, 700, .9, 1, sit=False, arm=[(30, 40), (46, 80)]) if False else ""
    b += mikhailitsa(740, 760, .9, 1, arm=[(10, 40), (40, 70)], arm2=[(-10, 40), (30, 70)]) + virgin_icon(756, 548, 60)
    b += luka(1180, 760, 1.05, 1, arm=[(20, 20), (62, 90)]) + rect(1224, 420, 7, 320, "#6a4a2a")
    b += "".join(line(1228, 480 + k * 40, 1236, 480 + k * 40, "#2a1a10", 3) for k in range(7))
    b += mark(1050, 790, .95, 1)
    return svg(b)


def c02_foreboding():
    b = sky("dusk") + stars(7, 40, 300) + hill(520, "#2a2a44", 5, 20) + hill(560, "#232338", 8, 20)
    b += ground(600, "#2a3a2a", "#141c18", 6, "#2a4a2a")
    b += glow(800, 640, 500, "#ff9a40", .35) + fire(780, 760, 1.5)
    # artel around the fire
    ps = [(540, "#b8b0a0", "#5a4630", 1), (630, "#a8a090", "#3a2e24", 1), (960, "#c4b8a0", "#6a5a44", -1), (1060, "#9a9488", "#2a2420", -1)]
    for px, c, h, f in ps:
        b += mason(px, 790, .95, f, coat=c, hair=h, sit=True, arm=[(30, 60), (60, 80)])
    b += mikhailitsa(1160, 800, .95, -1, sit=True, arm=[(10, 60), (30, 90)]) + mark(440, 800, .95, 1, sit=True)
    b += cart(1380, 640, .7, -1) + ox(1500, 650, .55, -1) + "".join(ell(x, 800, 70, 16, "#4a3220") for x in (590, 1010, 500))
    b += luka(220, 800, 1.1, -1, arm=[(30, 40), (6, 60)], arm2=[(-4, 60), (6, 108)]) if False else luka(250, 790, 1.1, 1, arm=[(10, 56), (6, 90)])
    b += rect(250, 600, 6, 4, "#000") + light_pool(780, 800, 420, 60, "#ff9a40", .25) + dark(.2, "#0a0a28")
    return svg(b)


def c03_dnieper_view():
    b = sky("pale") + clouds(4, 5, 80, 200, "#ffffff", .7)
    # the right bank: green slopes with the city
    b += path("M0 330 C200 300 400 320 600 270 C800 240 1100 260 1600 230 L1600 520 L0 520 Z", "#7aa05a") + path("M0 400 C300 360 700 360 1000 330 C1300 310 1500 330 1600 320 L1600 520 L0 520 Z", "#5a8a46")
    b += church(1160, 360, 1.15) + church(520, 372, .8, "#f0e8d8", "#e0b440") + church(870, 350, .7)
    b += "".join(rect(100 + k * 170, 380 + (k % 3) * 6, 70, 40, "#e0d4b6") + path(f"M{96+k*170} 382 L{135+k*170} 352 L{174+k*170} 382 Z", "#a8553a") for k in range(9) if 480 < 100 + k * 170 < 1560 or k < 3)
    b += "".join(poplar(60 + k * 118, 440 + (k % 4) * 16, 150 + (k * 37) % 70, seed=k) for k in range(14))
    # river
    b += waves(470, 640, 3, ("#4a78a0", "#5a8ab0", "#8ab4d0")) + boat(520, 590, .5, 1, "#4a3a2c", "#efe6d2") + boat(1180, 560, .4, -1, "#3a2a1c")
    # the flat left bank meadow with the artel
    b += hill(640, "#8aaa58", 2, 20) + vgrad(0, 700, W, 200, "#8aaa58", "#5a7a3a") + tufts(6, 720, 880, 50, "#4a6a34")
    b += conifer(1480, 760, 280, seed=2) + tree(130, 760, 300, seed=7) + tree(1360, 740, 220, seed=3)
    for i, (px, c, h) in enumerate(((560, "#b8b0a0", "#5a4630"), (660, "#a8a090", "#3a2e24"), (900, "#c4b8a0", "#6a5a44"), (990, "#9a9488", "#2a2420"))):
        b += mason(px, 800 + (i % 2) * 20, 1.0, 1, coat=c, hair=h)
    b += luka(780, 810, 1.1, 1, arm=[(26, 20), (70, 20)]) + mikhailitsa(1090, 800, .95, -1) + mark(450, 810, 1.0, 1, arm=[(30, 20), (60, 20)])
    b += cart(280, 780, .8, 1)
    return svg(b)


def c03_house_on_piles():
    b = logwall(640, "#4a3022", 9)
    # three-tier folding iconostasis on the back wall
    b += rect(300, 70, 1000, 480, "#2a1810") + rect(310, 80, 980, 460, "#e0b84c", 0, op(.15))
    for tier, y in enumerate((100, 240, 380)):
        for i in range(6 if tier == 0 else 5):
            ix = 330 + i * (160 if tier == 0 else 190)
            if (tier + i) % 3 == 0:
                b += virgin_icon(ix, y, 80 if tier == 0 else 90)
            elif (tier + i) % 3 == 1:
                b += angel_icon(ix, y, 80 if tier == 0 else 90)
            else:
                b += rect(ix, y, 80, 108, "#e5bd58") + rect(ix, y, 80, 108, "none", e='stroke="#9a2a24" stroke-width="3"') + circ(ix + 40, y + 36, 16, "#f1cdb0") + path(f"M{ix+20} {y+108} L{ix+26} {y+60} L{ix+54} {y+60} L{ix+60} {y+108} Z", "#3a4a7a")
    b += "".join(rect(310, y + 124 if y < 380 else y + 140, 980, 8, "#5a3a22") for y in (100, 240)) + rect(290, 60, 1020, 14, "#5a3a22")
    # lamps
    b += "".join(lampada(x, 574, 1.1, 120) for x in (420, 640, 960, 1180)) + vigil_lamp(800, 600, 1.2) + glow(800, 330, 760, "#ff9a50", .25)
    # floor boards, a lectern with the sealed angel
    b += lectern(1040, 800, 1.5) + angel_icon(1002, 560, 80) if False else ""
    b += lectern(740, 830, 1.5) + g(angel_icon(0, 0, 110), 700, 604, 1) if False else ""
    b += lectern(780, 840, 1.6) + g(angel_icon(0, 0, 100), 730, 596, 1)
    # Luka reads, masons sing
    b += luka(600, 840, 1.25, 1, arm=[(34, 40), (86, 20)], arm2=[(-4, 54), (40, 20)])
    for i, (px, c, h, f) in enumerate(((220, "#b8b0a0", "#5a4630", 1), (360, "#a8a090", "#3a2e24", 1), (1010, "#c4b8a0", "#6a5a44", -1), (1160, "#9a9488", "#2a2420", -1), (1300, "#b0a898", "#4a3a28", -1))):
        b += mason(px, 850 + (i % 2) * 14, 1.15, f, coat=c, hair=h, arm=[(8, 60), (10, 100)])
    b += mikhailitsa(1440, 860, 1.15, -1, arm=[(0, 60), (-10, 100)]) + mark(470, 860, 1.1, 1)
    b += dark(.32) + steam(8, 300, 600, 4, .06)
    return svg(b)


def c03_two_chosen_vessels():
    b = sky("day") + clouds(6, 5, 60, 220) + hill(430, "#8aaa68", 4, 18)
    b += waves(430, 560, 2, ("#4a78a0", "#5a8ab0", "#8ab4d0"))
    b += pier(1200, 560, 190, 300) + pier(1450, 560, 190, 320) + path("M1200 300 L1450 320", "none", "#2a2a30", 8)
    b += vgrad(0, 560, W, 340, "#a89870", "#6a5a3a") + "".join(rect(100 + k * 190, 640 + (k % 2) * 40, 90, 40, "#8a6a42") for k in range(4) if k != 1)
    b += logs_stack(1220, 780, 300, 3)
    b += forge(470, 640, 1.8) + anvil(800, 800, 1.4) + glow(470, 560, 400, "#ff7a30", .35)
    b += marai(660, 820, 1.4, 1, arm=[(34, 60), (70, 90)], arm2=[(-4, 60), (30, 96)]) + pimen(1010, 840, 1.4, -1, arm=[(10, 60), (-6, 90)], arm2=[(-10, 60), (-24, 70)])
    b += path("M980 700 l50 -12 l8 40 l-50 12 Z", "#efe6d2")
    b += mason(1300, 840, 1.0, -1, coat="#a8a090", hair="#3a2e24") + mason(180, 850, 1.0, 1, coat="#b8b0a0", hair="#6a5a44") + rect(150, 560, 8, 290, "#4a3a2a")
    return svg(b)


def c04_bridge_chains():
    b = sky("pale") + clouds(2, 4, 60, 160) + hill(480, "#9ab07a", 4, 14)
    b += waves(470, 620, 4, ("#4a78a0", "#5a8ab0", "#9ac0d8"))
    # piers
    b += "".join(pier(x, 600, 170, 250) for x in (160, 560, 960, 1360))
    # chains laid on top
    b += "".join(chain_span(x, 236, x + 400, 236, 36) for x in (160, 560, 960))
    # working deck / ground in front
    b += vgrad(0, 600, W, 300, "#9a8a66", "#5a4a30") + rect(0, 600, W, 14, "#6a5a3a")
    # snow heap beside the work
    b += path("M1040 760 C1080 690 1200 680 1300 720 C1380 700 1470 730 1500 780 L1500 800 L1040 800 Z", "#f2f4f8") + ell(1250, 780, 220, 22, "#d6dce8")
    b += anvil(660, 800, 1.5) + path("M560 760 L760 754", "none", "#6a6a72", 22) + glow(660, 740, 140, "#ff9a30", .4)
    b += marai(520, 830, 1.3, 1, arm=[(56, -40), (86, -96)], arm2=[(40, -10), (70, -80)]) + path("M634 322 L700 250", "none", "#5a3a22", 12) + rect(670, 214, 80, 44, "#3a3a42", 0, 'transform="rotate(45 710 236)"')
    b += yakov(900, 850, 1.2, -1, arm=[(10, 60), (-10, 70)], hat=None) + man(1020, 850, 1.1, -1, coat="#3a3a4a", moust="#6a4a2a", hair="#6a4a2a", hat="cap") + man(1150, 850, 1.1, -1, coat="#5a5a60", hair="#c4a470", beard=("#c4a470", 50))
    b += mason(300, 840, 1.1, 1, coat="#b0a898", hair="#3a2e24") + mason(1480, 850, 1.1, -1, coat="#a8a090", hair="#6a5a44")
    return svg(b)


def c04_pimen_in_town():
    b = sky("pale") + clouds(1, 4, 60, 200, "#fff", .5)
    # river and ferry behind
    b += waves(300, 470, 6, ("#5a86ac", "#6a96b8", "#9ac0d8")) + boat(1250, 440, .9, -1, "#4a3a2c", None)
    b += "".join(mason(1190 + k * 55, 430, .3, 1, coat="#b8b0a0", hair="#5a4630") for k in range(4)) + hill(300, "#8aaa68", 3, 14)
    # embankment street with houses
    b += rect(0, 470, W, 430, "#a89c82") + rect(0, 460, W, 12, "#6a5a42")
    b += wallhouse(260, 520, 1.1, "#ece4cc", "#8a4a3a") + wallhouse(640, 520, 1.1, "#d6c8a4", "#3f6a4a")
    b += "".join(line(x, 500, x, 720, "#00000012", 3) for x in range(60, W, 80))
    # tea-table with merchants and gentlemen
    b += table(1000, 650, 420, 220, "#efe6d2") + samovar(1000, 640, .9) + cup(910, 650, .9) + cup(1090, 656, .9)
    b += man(780, 780, 1.1, 1, coat="#3a3a5a", beard=("#5a3a28", 56), hat=None, sit=True, seat="#4a3424") + man(1270, 790, 1.1, -1, coat="#5a4a2a", hair="#2a2a2a", moust="#2a2a2a", sit=True, seat="#4a3424")
    b += man(1440, 880, 1.15, -1, coat="#2a3a4a", hat="cap") + woman(420, 880, 1.1, 1, dress="#7a5a8a", hat="straw")
    b += pimen(640, 880, 1.4, 1, arm=[(30, 50), (60, 36)], arm2=[(-10, 60), (6, 100)], tilt=8)
    b += cart(1500, 870, .5, -1) if False else ""
    b += tufts(3, 860, 890, 4, "#7a6a4a")
    return svg(b)


def c04_ladys_parlour():
    b = parlour()
    b += window(1100, 150, 280, 330, ("#9ab0c8", "#d6dce6"), rain=False, garden=True)
    b += frame(260, 170, 220, 280, "#6a4a3a") + frame(560, 220, 150, 190, "#4a5a50")
    b += rug(800, 800, 640, "#6a2a30")
    b += table_round(800, 570, 430, "#f4efe2") + samovar(850, 580, .9) + tea_set(740, 590, 1.0) + plate(930, 600, "#b8602c", .7)
    # the lady sits, listening eagerly; Pimen opposite, head to one side, beard on his chest
    b += woman(520, 840, 1.25, 1, dress="#b04a6a", hair="#6a4a34", style="bun", sit=True, seat="#6a3a40", arm=[(30, 50), (84, 60)], tilt=-4)
    b += pimen(1130, 860, 1.5, -1, sit=True, seat="#4a3424", arm=[(-10, 50), (-50, 40)], arm2=[(-4, 60), (-20, 100)], tilt=10)
    b += lamp(1480, 560, .9) if False else ""
    b += light_pool(800, 800, 560, 56, "#ffd890", .18) + dark(.12)
    return svg(b)


def c04_schoolboy_and_orders():
    b = parlour()
    b += window(300, 160, 280, 320, ("#aab0c0", "#dcdce6"), rain=False, garden=True)
    # door at the right where the schoolboy lounges
    b += doorway(1350, 700, 240, 520, "#2e222a") + rect(1240, 290, 220, 20, "#00000020")
    b += child(1370, 700, 1.6, -1, col="#3a4a6a", hair="#6a4a34") if False else ""
    b += man(1380, 700, .78, -1, coat="#3a4a6a", hair="#6a4a34", style="short", tilt=14, arm=[(-20, 60), (-46, 70)], arm2=[(-30, 50), (-36, 96)]) + rect(1310, 580, 40, 54, "#6a2a20", 0, 'transform="rotate(-8 1330 600)"')
    b += rug(640, 810, 560, "#6a2a30")
    b += table_round(620, 580, 480, "#f4efe2")
    b += "".join(rect(480 + k * 30, 500, 10, 76, "#f4efe2") + ell(485 + k * 30, 500, 5, 3, "#d6c89a") for k in range(5)) + "".join(path(f"M{485+k*30} 497 q4 -10 0 -18 q-4 8 0 18", "#ffd04a") for k in range(5))
    b += purse(760, 568, 1.2) + samovar(900, 590, .8)
    b += woman(400, 850, 1.25, 1, dress="#b04a6a", hair="#6a4a34", style="bun", arm=[(30, 20), (100, 10)], tilt=-5)
    b += pimen(880, 860, 1.5, -1, arm=[(-30, 40), (-70, 20)], arm2=[(-4, 60), (-8, 100)], tilt=10) + rect(742, 540, 18, 12, "#e8d8b0")
    b += light_pool(640, 800, 540, 54, "#ffd890", .16) + dark(.1)
    return svg(b)


def c05_lady_sends_for_pimen():
    # prayer room on piles: the masons hurriedly swap the icons; the lady sweeps in
    b = logwall(640, "#4a3022", 14)
    b += rect(280, 100, 560, 440, "#2a1810") + shelf(280, 540, 560, False)
    b += virgin_icon(320, 150, 130) + rect(520, 150, 130, 176, "#7a5a3a") + rect(530, 160, 110, 156, "#8a6a42") + rect(690, 150, 120, 164, "#6a4a30") + lampada(700, 440, .9, 340) + vigil_lamp(480, 540, .9)
    b += "".join(rect(940 + k * 90, 670 - k * 8, 80, 60, "#7a5a3a") + rect(940 + k * 90, 670 - k * 8, 80, 8, "#5a3a22") for k in range(3))
    b += angel_icon(1010, 280, 100)
    # masons at work, Pimen wringing his hands
    b += mason(220, 850, 1.2, 1, coat="#b8b0a0", hair="#5a4630", arm=[(30, 20), (50, -30)]) + mason(420, 860, 1.2, -1, coat="#a8a090", hair="#3a2e24", arm=[(24, 20), (30, -40)])
    b += pimen(660, 860, 1.5, 1, arm=[(30, 56), (50, 50)], arm2=[(10, 56), (44, 56)], tilt=-6)
    b += mason(1020, 880, 1.2, 1, coat="#c4b8a0", hair="#6a5a44", arm=[(20, 30), (40, 80)])
    # the lady in the wide crinoline sweeps in at the right, with a lorgnette; the boy beside her
    b += woman(1360, 880, 1.35, -1, dress="#6a4a8a", hair="#8a6a44", style="bun", wide=2.0, arm=[(28, 40), (60, 20)]) + lorgnette(1262, 560, 1.1)
    b += child(1230, 880, 1.7, -1, col="#3a4a6a", hair="#c49a52") + mikhailitsa(900, 880, 1.2, -1, arm=[(0, 50), (6, 100)])
    b += dark(.3) + glow(700, 400, 600, "#ff9a50", .2)
    return svg(b)


def c05_the_lady_at_tea():
    b = logwall(640, "#4e3424", 16)
    b += rect(1180, 120, 300, 340, "#2a1810") + shelf(1180, 440, 300, True) + angel_icon(1210, 160, 110) + virgin_icon(1350, 180, 100) + vigil_lamp(1330, 440, 1.0) + glow(1300, 300, 400, "#ff9a50", .25)
    b += rug(780, 790, 600, "#5a2a28")
    b += table(780, 590, 520, 220, "#efe6d2") + samovar(790, 600, 1.1) + tea_set(670, 610, 1.1) + plate(920, 620, "#b8602c", .8)
    # the thin lady with lorgnette sits stiffly; masons and Mikhailitsa wait on her
    b += english_lady(1010, 850, 1.3, -1, sit=True, seat="#4a3424", hat=None, dress="#6a5a7a", arm=[(-10, 50), (-40, 70)]) if False else \
        woman(1010, 850, 1.3, -1, dress="#6a4a8a", hair="#8a6a44", style="bun", sit=True, seat="#4a3424", tilt=-3, arm=[(-4, 50), (-40, 56)]) + lorgnette(940, 640, 1.1)
    b += mikhailitsa(560, 880, 1.25, 1, arm=[(30, 30), (70, 30)], arm2=[(10, 50), (30, 100)])
    b += mason(330, 870, 1.25, 1, coat="#b8b0a0", hair="#5a4630", arm=[(8, 60), (12, 100)]) + mason(180, 880, 1.15, 1, coat="#a8a090", hair="#3a2e24")
    b += mason(1300, 880, 1.2, -1, coat="#c4b8a0", hair="#6a5a44")
    # the narrator in his corner shakes his head
    b += traveller(1450, 880, 1.15, -1, sit=False, tilt=-8, cloak="#3a2618", arm=[(-30, 50), (-40, 90)]) if False else storyteller(1480, 880, 1.2, -1, tilt=-8)
    b += dark(.28) + glow(800, 500, 500, "#ffb860", .2)
    return svg(b)


PICTURES = {n: f for n, f in globals().items() if n.startswith("c0") and callable(f)}
META = {
    "c01_inn_snowstorm": {"alt": "A dark crowded peasant inn at night: people sleep on the stove, the platforms and the floor while the innkeeper in a sheepskin hangs the key under the icon shelf.", "focus": [[0.52, 0.8], [0.68, 0.32], [0.82, 0.38]], "fx": "flicker"},
    "c01_bearskin_and_redhead": {"alt": "On the upper bench a gentleman in a bearskin coat sits up indignant, while a small red-haired man in the corner turns toward him.", "focus": [[0.27, 0.58], [0.47, 0.6], [0.8, 0.2]], "fx": "flicker"},
    "c02_artel_and_its_faith": {"alt": "Luka Kirilov leads a column of stonemasons along a dusty summer road, with young Mark and a cart behind.", "focus": [[0.68, 0.8], [0.45, 0.78], [0.78, 0.6]], "fx": None},
    "c02_the_two_icons": {"alt": "In a dim prayer-room, lamps burn before the icon of the Mother of God in the garden and the icon of the guardian angel.", "focus": [[0.55, 0.45], [0.27, 0.42], [0.2, 0.9]], "fx": "flicker"},
    "c02_the_two_chosen_icons": {"alt": "Close view of the two beloved icons on a table by a lamp: the Mother of God in the garden and the winged angel with a cross and a flaming sword.", "focus": [[0.65, 0.35], [0.25, 0.35], [0.5, 0.65]], "fx": "flicker"},
    "c02_artel_on_the_march": {"alt": "Summer meadows: Luka strides ahead with a notched measuring-rod, Mikhailitsa rides the cart holding an icon, the masons walk behind and a shepherd stands far off.", "focus": [[0.74, 0.8], [0.47, 0.76], [0.75, 0.6]], "fx": None},
    "c02_foreboding": {"alt": "At dusk the weary artel sits around a fire on the steppe while Luka stands apart with his hand on the pouch on his chest.", "focus": [[0.5, 0.82], [0.15, 0.8], [0.5, 0.45]], "fx": "flicker"},
    "c03_dnieper_view": {"alt": "The masons stand on the flat left bank of the broad Dnieper and look across at the city on its green hills with white churches and poplars.", "focus": [[0.5, 0.82], [0.72, 0.42], [0.4, 0.45]], "fx": None},
    "c03_house_on_piles": {"alt": "Inside the prayer-room on piles Luka reads from a book beside the lectern with the sealed angel icon while the masons stand singing under many lamps.", "focus": [[0.5, 0.75], [0.5, 0.35], [0.82, 0.78]], "fx": "flicker"},
    "c03_two_chosen_vessels": {"alt": "At the bridge site old Marai stands by his forge and anvil while small, rosy Pimen Ivanov smiles with his papers under his arm.", "focus": [[0.42, 0.75], [0.64, 0.8], [0.3, 0.62]], "fx": None},
    "c04_bridge_chains": {"alt": "Four granite piers carry iron chains while old Marai swings a sledge on a thick bolt at an anvil and English engineers look on beside a heap of snow.", "focus": [[0.4, 0.8], [0.62, 0.8], [0.45, 0.32]], "fx": None},
    "c04_pimen_in_town": {"alt": "On a riverside street Pimen Ivanov bows among merchants at a tea-table, with a ferry crossing the river behind.", "focus": [[0.4, 0.78], [0.63, 0.65], [0.78, 0.5]], "fx": None},
    "c04_ladys_parlour": {"alt": "In a drawing-room a fashionable young lady listens eagerly at her tea-table to Pimen Ivanov, who tilts his head with a honeyed look.", "focus": [[0.32, 0.65], [0.7, 0.7], [0.5, 0.58]], "fx": None},
    "c04_schoolboy_and_orders": {"alt": "In the drawing-room the lady hands money to Pimen while wax candles stand on the table and a lazy schoolboy lounges in the doorway.", "focus": [[0.5, 0.65], [0.28, 0.78], [0.85, 0.65]], "fx": "flicker"},
    "c05_lady_sends_for_pimen": {"alt": "In the prayer-room the masons hurry to swap the icons while Pimen wrings his hands and the lady in a wide crinoline sweeps in with a lorgnette and her small son.", "focus": [[0.43, 0.82], [0.83, 0.65], [0.3, 0.3]], "fx": "flicker"},
    "c05_the_lady_at_tea": {"alt": "A tall thin lady with a lorgnette sits stiffly at a tea-table with a samovar while broad masons and Mikhailitsa wait on her and the narrator shakes his head in the corner.", "focus": [[0.63, 0.75], [0.5, 0.7], [0.82, 0.3]], "fx": "flicker"},
}

if __name__ == "__main__":
    import os
    os.makedirs("art", exist_ok=True)
    for n, f in PICTURES.items():
        open(f"art/{n}.svg", "w").write(f())

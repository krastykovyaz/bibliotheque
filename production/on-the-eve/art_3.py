#!/usr/bin/env python3
"""On the Eve: illustrations of block 3, chapters XI-XV (Insarov moves to Kuntsevo; first visit; the vanishing; the puppies and Bulgaria; the outing to Tsaritsyno)."""
from eve_common import *


# ---------------------------------------------------------------- helpers (b3_)
def b3_cap(x, y, s=1.0, flip=1):
    """Insarov's odd cap with flaps over the ears, sitting on his head (call right after insarov(x, y, s, flip, ...))."""
    return g(path("M-24 -338 C-22 -366 30 -368 34 -338 Z", "#3a3a40") + rect(-26, -340, 62, 9, "#2a2a30", 3) + path("M-26 -336 L-34 -306 L-18 -304 L-14 -334 Z", "#3a3a40") + path("M24 -334 L34 -302 L44 -308 L38 -338 Z", "#3a3a40"), x, y, s * 1.02, flip)


def b3_clip(cid, x, y, w, h, inner):
    return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'


def b3_bench(x, y, w=300, col="#5a3e26"):
    """y = floor; seat at y-100."""
    return rect(x, y - 106, w, 14, col, 3) + rect(x, y - 214, w, 12, col, 3) + rect(x, y - 190, w, 10, col, 3) + rect(x + 10, y - 92, 12, 92, col) + rect(x + w - 22, y - 92, 12, 92, col) + rect(x + 6, y - 214, 12, 120, col) + rect(x + w - 18, y - 214, 12, 120, col)


def b3_bush(x, y, s=1.0, col="#4a6a38", bloom=None, seed=3):
    r = R(seed)
    b = "".join(ell(r.uniform(-90, 90), -r.uniform(30, 150), r.uniform(40, 70), r.uniform(30, 52), r.choice([col, "#3a5a2e", "#567a42"])) for _ in range(12))
    if bloom:
        b += "".join(circ(r.uniform(-100, 100), -r.uniform(40, 190), r.uniform(7, 13), r.choice(bloom)) for _ in range(40))
    return g(b, x, y, s)


def b3_puppy(x, y, s=1.0, flip=1, col="#a8825a"):
    return g(ell(0, -22, 30, 17, col) + circ(30, -34, 15, col) + path("M24 -46 L22 -66 L36 -50 Z", "#6a4a2a") + circ(37, -34, 3, INK) + path("M-26 -26 q-18 -8 -16 -24", "none", col, 8) + ell(-14, -4, 8, 6, col) + ell(16, -4, 8, 6, col), x, y, s, flip)


def b3_boots_up(x, y, s=1.0):
    return g(limb("M-16 0 L-26 -100", "#3a3a40", 30) + limb("M16 0 L34 -92", "#3a3a40", 30) + ell(-16, 6, 14, 24, INK) + ell(18, 6, 14, 24, INK), x, y, s)


def b3_monastery(x, y, s=1.0):
    b = rect(-380, -150, 760, 150, "#efe8d8") + rect(-380, -160, 760, 12, "#b84a3a")
    for tx in (-380, 330):
        b += rect(tx - 20, -250, 70, 250, "#efe8d8") + path(f"M{tx-30} -250 L{tx+15} -330 L{tx+60} -250 Z", "#3a6a5a")
    b += rect(-120, -270, 240, 120, "#f4eee0") + rect(-30, -330, 60, 60, "#f4eee0")
    for dx, dy, r in ((-70, -290, 36), (70, -290, 36), (0, -360, 46)):
        b += path(f"M{dx-r} {dy} C{dx-r*1.2:.0f} {dy-r*1.2:.0f} {dx} {dy-r*2.2:.0f} {dx} {dy-r*2.3:.0f} C{dx} {dy-r*2.2:.0f} {dx+r*1.2:.0f} {dy-r*1.2:.0f} {dx+r} {dy} Z", "#d8a83a") + line(dx, dy - r * 2.3, dx, dy - r * 2.9, "#d8a83a", 5)
    b += "".join(rect(wx, -110, 22, 40, "#4a5060", 8) for wx in (-300, -230, 230, 300)) + rect(-24, -90, 48, 90, "#4a3024", 20)
    return g(b, x, y, s)


def b3_ruins(x, y, s=1.0):
    """The gloomy red-brick Gothic castle of Tsaritsyno, half-ruined."""
    b = rect(-340, -230, 680, 230, "#8a4a3a") + rect(-340, -240, 680, 14, "#c8b8a0")
    for i, tx in enumerate(range(-340, 340, 56)):
        b += rect(tx, -272, 34, 34, "#8a4a3a") if i % 3 != 1 else ""
    for tx, th in ((-380, 380), (300, 340)):
        b += rect(tx, -th, 86, th, "#7a3e30") + path(f"M{tx-6} {-th} L{tx+43} {-th-70} L{tx+92} {-th} Z", "#4a3a3a") + rect(tx + 26, -th + 70, 34, 70, "#2a2024", 14)
    for wx in range(-280, 260, 100):
        b += path(f"M{wx} -90 L{wx} -170 Q{wx+20} -200 {wx+40} -170 L{wx+40} -90 Z", "#2a2024")
    b += path("M-120 -230 L-90 -300 L-60 -250 L-30 -310 L20 -230 Z", "#8a4a3a") + path("M120 -240 L150 -300 L200 -240 Z", "#8a4a3a")
    b += rect(-34, -100, 68, 100, "#2a2024", 30) + "".join(rect(bx, by, 22, 10, "#6a342a") for bx, by in ((-200, -200), (60, -150), (180, -60), (-300, -40)))
    return g(b, x, y, s)


def b3_arbour(x, y, s=1.0, col="#f4eedc"):
    b = rect(-150, -20, 300, 20, "#d0c8b4") + "".join(rect(cx - 8, -230, 16, 212, col) for cx in (-130, -50, 50, 130)) + rect(-170, -250, 340, 22, col) + path("M-150 -250 Q0 -400 150 -250 Z", "#c8a888") + circ(0, -392, 14, "#d8a83a") + rect(-4, -392, 8, 40, "#d8a83a")
    return g(b, x, y, s)


def b3_boat(x, y, s=1.0, col="#b83a32", flip=1):
    b = path("M-300 -60 L300 -60 C280 0 200 22 0 22 C-200 22 -280 0 -300 -60 Z", col) + path("M-290 -48 L290 -48", "none", "#e8c85a", 8) + path("M-300 -60 L-330 -90 L-290 -62 Z", col) + path("M300 -60 L330 -90 L290 -62 Z", col)
    return g(b, x, y, s, flip)


def b3_pond(y0=480, still=True):
    b = vgrad(0, y0, W, H - y0, "#5ad0a8", "#2a8a74", "#1e6a5c")
    r = R(8)
    for _ in range(40):
        x, y = r.uniform(0, W), r.uniform(y0 + 20, H)
        b += line(x, y, x + r.uniform(60, 160), y, "#a8f0d0", 3, op(.35))
    return b


def b3_far_trees(y, seed, col=("#2e4a2a", "#3a5a30", "#264022"), n=26):
    r = R(seed)
    return "".join(ell(r.uniform(-40, W + 40), y + r.uniform(-30, 14), r.uniform(60, 130), r.uniform(50, 100), r.choice(col)) for _ in range(n))


def b3_hamper(x, y, s=1.0):
    return g(rect(-60, -50, 120, 50, "#a8803a", 6) + path("M-60 -50 Q0 -110 60 -50", "none", "#7a5a28", 8) + rect(-60, -32, 120, 6, "#7a5a28") + rect(-4, -56, 8, 14, "#d8d0b8"), x, y, s)


def b3_bottle(x, y, s=1.0, col="#2a5a3a"):
    return g(rect(-10, -50, 20, 50, col, 6) + rect(-5, -72, 10, 24, col) + rect(-5, -76, 10, 6, "#d8d0b8"), x, y, s)


def b3_roomdoor(x, y, w=170, h=470):
    return rect(x - 14, y - 14, w + 28, h + 14, "#2a1a14") + rect(x, y, w, h, "#4a3220") + rect(x + 14, y + 14, w - 28, 170, "#3a2616") + rect(x + 14, y + 220, w - 28, 210, "#3a2616") + circ(x + w - 24, y + h * .55, 8, GOLD)


# ---------------------------------------------------------------- XI
def b3_insarov_room(night=False):
    b = wall("#8a7c62", "#7c6e54", "#4a3220", 640) + window(1100, 110, 260, 340, ("#aebcc8", "#dce0dc"), rain=False, seed=33, curtain=None, garden=True)
    b += rect(70, 140, 340, 14, "#5a4028") + books(90, 140, 7) + books(250, 140, 5) + rect(70, 300, 340, 14, "#5a4028") + books(100, 300, 6) + books(280, 300, 4)
    b += rug(760, 840, 620, "#5a3a2c")
    return b


def b3_room_unpack():
    b = b3_insarov_room()
    b += g(rect(-210, -26, 420, 20, "#5a4028") + rect(-196, -6, 18, 130, "#4a3220") + rect(178, -6, 18, 130, "#4a3220") + rect(-170, -70, 130, 44, "#efe6d2", 3) + rect(-20, -60, 90, 34, "#d8cdb0", 3), 880, 650, 1.0)
    b += g(rect(-100, -60, 200, 60, "#6a4a2c", 8) + rect(-100, -34, 200, 8, "#3a2a1a") + circ(0, -34, 8, GOLD), 1230, 770, 1.0)
    b += line(250, 560, 330, 780, "#7a5a30", 8) + path("M300 740 L360 790 L270 800 Z", "#c8a84a")
    b += insarov(560, 860, 1.6, 1, arm=[(46, 74), (108, 112)], arm2=[(40, 64), (96, 100)]) + spots(4, 14, 400, 700, ["#e8e0c8"], 2, 4)
    return b


def b3_dinner():
    b = b3_insarov_room()
    b += bersenev(420, 870, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(30, 70), (90, 40)]) + insarov(1180, 870, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(30, 80), (60, 100)])
    b += table(800, 650, 520, 190, "#e9e2d0") + g(circ(0, -22, 36, "#3a3a40") + rect(-40, -34, 80, 8, "#2a2a30") + path("M-36 -52 q36 -30 72 0", "none", "#d8d0c0", 5, op(.5)), 730, 668, 1.0)
    b += plate(900, 662, "#a8a060", 1.0) + plate(640, 664, "#b8602c", .9) + cup(1000, 672, 1.0) + spots(5, 12, 100, 500, ["#f0e8d0"], 1.5, 3)
    return b


def b3_dawn_river():
    b = vgrad(0, 0, W, 560, "#9a98c0", "#f0c0a0", "#fae0b0") + circ(1020, 450, 90, "#fbe9b0") + glow(1020, 450, 420, "#ffd8a0", .45)
    b += hill(430, "#7a8a78", 40, 18) + hill(470, "#5a7058", 41, 14) + b3_far_trees(480, 42, ("#3a5238", "#4a6a40", "#2e4630"), 22)
    b += vgrad(0, 500, W, 220, "#c8b0a8", "#6a7a98") + "".join(line(300 + x, 540 + (x * 5) % 130, 460 + x, 540 + (x * 5) % 130, "#fbe0b0", 4, op(.5)) for x in range(0, 1300, 170))
    b += ell(800, 520, 900, 40, "#f6e4d0", op(.35)) + path("M0 690 C300 660 900 700 1600 670 L1600 900 L0 900 Z", "#5a6e44") + tufts(43, 710, 900, 70, "#8aaa5a") + spots(44, 40, 700, 880, ["#f4efe8", "#f0d870"], 3, 6)
    b += g(rect(-60, -50, 120, 50, "#c8b890") + path("M-70 -48 L0 -100 L70 -48 Z", "#8a5a3a"), 220, 700, .8)
    b += insarov(740, 880, 1.7, 1, coat="#2c2c34", arm=[(26, 60), (70, 40)], arm2=[(-8, 62), (4, 112)]) + g(rect(-9, -26, 18, 26, "#f4f0e4", 3) + ell(0, -26, 9, 3, "#fff"), 886, 700, 1.4) + g(rect(-30, 0, 60, 14, "#d8c8a0"), 880, 724, 1.0)
    b += line(560, 880, 1060, 880, "#4a6a34", 4, op(.0))
    return b


def b3_shubin_arrives():
    b = b3_insarov_room() + b3_roomdoor(1280, 190)
    b += g(rect(-170, -26, 340, 20, "#5a4028") + rect(-156, -6, 16, 120, "#4a3220") + rect(140, -6, 16, 120, "#4a3220") + rect(-120, -64, 80, 38, "#efe6d2", 3) + rect(0, -70, 70, 44, "#7a2a2a", 3), 540, 660, 1.0)
    b += bersenev(230, 880, 1.5, 1, arm=[(20, 72), (60, 70)]) + insarov(640, 880, 1.55, 1, arm=[(30, 70), (70, 100)])
    b += shubin(1110, 890, 1.6, -1, arm=[(-34, 40), (-80, 10)], arm2=[(-8, 62), (14, 100)])
    return b


def b3_moskva_walk():
    b = sky("day") + clouds(12, 4, 60, 220) + hill(440, "#8aa070", 45, 18)
    b += vgrad(0, 430, W, 190, "#7ab4cc", "#4a8aa8") + "".join(line(100 + x, 470 + (x * 3) % 110, 240 + x, 470 + (x * 3) % 110, "#d8f0f4", 3, op(.5)) for x in range(0, 1500, 190))
    b += g(rect(-60, -70, 120, 70, "#e8dcc0") + rect(-18, -140, 36, 70, "#e8dcc0") + path("M-24 -140 Q0 -190 24 -140 Z", "#3a6a8a"), 1240, 440, 1.0) + b3_far_trees(430, 46, ("#4a6a40", "#5a7a48", "#3a5a34"), 12)
    b += path("M0 600 C400 580 1200 580 1600 600 L1600 900 L0 900 Z", "#7a9a52") + tufts(47, 650, 900, 60, "#9aba68") + path("M0 700 C500 670 1100 690 1600 660 L1600 760 C1100 790 500 770 0 800 Z", "#cdb98c", e=op(.9))
    b += shubin(400, 840, 1.6, 1, arm=[(34, 20), (60, -40)], arm2=[(-8, 62), (14, 100)]) + insarov(800, 850, 1.6, 1) + b3_cap(800, 850, 1.6, 1) + bersenev(1180, 860, 1.6, 1, arm=[(14, 66), (40, 70)])
    return b


# ---------------------------------------------------------------- XII
def b3_shubin_announces():
    b = drawing_room(night=False, seed=51)
    b += zoya(1050, 880, 1.4, -1, arm=[(14, 60), (40, 40)]) + elena(540, 870, 1.55, -1, arm=[(0, 70), (-10, 100)], arm2=[(-6, 58), (10, 98)])
    b += shubin(250, 880, 1.6, 1, arm=[(34, -20), (40, -92)], arm2=[(-8, 62), (14, 100)])
    return b


def b3_first_visit():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, night=False, seed=52, rugcol="#5a2a3c", wx=1180)
    b += lamp(800, 676, .9, "#e0a04a", halo=True)
    b += chair(300, 870, 1.5) + bersenev(310, 870, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(30, 70), (70, 80)])
    b += g(table(0, 0, 330, 140, "#7a5a3a"), 800, 690, 1.0) + books(700, 700, 3)
    b += insarov(1020, 870, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(30, 70), (50, 100)]) + g(sofa(0, 0, 380, "#5a2e34"), 1330, 800, 0.8) if False else ""
    b += insarov(1080, 870, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(30, 70), (50, 100)])
    b += elena(560, 880, 1.55, 1, sit=True, seat="#5a2e34", arm=[(10, 60), (40, 80)])
    return b


def b3_night_road():
    b = starsky(55, 80, 560, "#0a0e28", "#262c58") + moon(1260, 170, 56) + hill(500, "#1e2a34", 56, 22) + grass(560, ("#2a3e32", "#142218"), 57, 50)
    b += path("M760 560 L880 560 L1200 900 L260 900 Z", "#4a5260", e=op(.9))
    b += tree(260, 640, 420, seed=58, leaf=("#1e3224", "#26402c", "#16261a")) + tree(1400, 700, 480, seed=59, leaf=("#1e3224", "#26402c", "#16261a"))
    b += g(rect(-60, -50, 120, 50, "#3a3a46") + path("M-70 -48 L0 -100 L70 -48 Z", "#2a2a34") + rect(-30, -40, 24, 24, "#ffc873"), 500, 600, .8)
    b += bersenev(620, 880, 1.5, 1, arm=[(14, 66), (30, 90)]) + insarov(900, 870, 1.5, 1, tilt=0) + "".join(circ(1260, 170, 8, "#f4ecd0", op(.0)) for _ in range(1))
    b += rect(0, 0, W, H, "#0a1030", e=op(.22))
    return b


def b3_sand_window():
    b = starsky(60, 90, 700, "#0a0e28", "#262c58") + moon(240, 150, 50)
    b += rect(0, 700, W, 200, "#1e2e22") + tufts(61, 720, 900, 60, "#3a5a38") + tree(1450, 760, 560, seed=62, leaf=("#1e3224", "#26402c", "#16261a"))
    b += rect(380, 0, 840, 760, "#6a604c") + "".join(rect(380, y, 840, 4, "#4a4232") for y in range(40, 760, 80)) + rect(380, 700, 840, 60, "#4a4232")
    inner = rect(560, 120, 480, 400, "#d8a85a") + glow(800, 350, 320, "#ffe0a0", .7) + rect(560, 330, 480, 12, "#6a4a2c") + books(600, 332, 6) + candle(980, 520, 1.1)
    inner += bersenev(800, 800, 1.35, -1, arm=[(30, 70), (60, 110)], arm2=[(-10, 70), (-40, 120)])
    b += b3_clip("b3cl1", 560, 120, 480, 400, inner)
    b += rect(540, 100, 520, 24, "#2a1a14") + rect(540, 516, 520, 24, "#2a1a14") + rect(540, 100, 24, 440, "#2a1a14") + rect(1036, 100, 24, 440, "#2a1a14") + rect(520, 540, 560, 22, "#3a261c")
    b += rect(0, 0, W, H, "#0a1030", e=op(.12)) + "".join(circ(480 + i * 14, 560 + (i % 3) * 20, 3, "#e8d8b0") for i in range(5))
    b += shubin(380, 890, 1.55, 1, arm=[(34, -30), (52, -92)], arm2=[(-8, 62), (14, 100)])
    return b


def b3_shubin_leaves():
    b = starsky(63, 90, 560, "#0a0e28", "#262c58") + moon(1180, 150, 54) + hill(480, "#1e2a34", 64, 20) + grass(540, ("#26382c", "#101a14"), 65, 50)
    b += path("M740 540 L860 540 L1300 900 L100 900 Z", "#5a6270", e=op(.9))
    for x0, wd in ((300, 110), (620, 80), (1000, 150), (1280, 120)):
        b += path(f"M{x0} 700 L{x0+wd} 700 L{x0+wd+260} 800 L{x0+260} 800 Z", "#1a2230", e=op(.45))
    b += tree(160, 700, 520, seed=66, leaf=("#1e3224", "#26402c", "#16261a")) + tree(1480, 740, 560, seed=67, leaf=("#1e3224", "#26402c", "#16261a"))
    b += g(rect(-60, -50, 120, 50, "#3a3a46") + path("M-70 -48 L0 -100 L70 -48 Z", "#2a2a34") + rect(-30, -40, 24, 24, "#ffc873"), 470, 570, .7) + glow(470, 540, 110, "#ffc873", .35)
    b += shubin(880, 880, 1.6, 1, tilt=8, arm=[(-6, 62), (4, 112)], arm2=[(-8, 62), (14, 108)])
    b += rect(0, 0, W, H, "#0a1030", e=op(.18))
    return b


# ---------------------------------------------------------------- XIII
def b3_bersenev_visits():
    b = wallroom("#8e9a78", "#7e8a68", lit=False, night=False, seed=71, rugcol="#4a3a5a", wx=1180)
    b += chair(1000, 870, 1.5) + g(table(0, 0, 380, 150, "#e9e2d0"), 760, 680, 1.0) + books(640, 690, 3) + cup(840, 690, 1.1)
    b += elena(480, 880, 1.6, 1, sit=True, seat="#5a2e34", arm=[(10, 60), (40, 80)])
    b += bersenev(1060, 880, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(30, 72), (50, 110)])
    return b


def b3_vanished():
    b = wall("#a89e82", "#988e72", "#4a3220", 640) + window(180, 120, 300, 380, ("#aebcc8", "#dce0dc"), rain=False, seed=72, curtain="#8a5a60", garden=True)
    b += rug(900, 850, 640, "#5a3a4a") + g(chair(0, 0, 1.0, "#4a2e1c"), 1100, 880, 1.5) + frame(1180, 150, 210, 150, "#4a5a50") + rect(640, 180, 300, 14, "#5a4028")
    b += bersenev(560, 880, 1.65, 1, arm=[(30, 64), (70, 70)], arm2=[(-6, 62), (4, 112)])
    b += elena(900, 890, 1.6, -1, tilt=-4, arm=[(10, 60), (20, 90)])
    return b


def b3_porridge():
    b = b3_insarov_room()
    b += g(table(0, 0, 640, 180, "#e4dcc8"), 820, 640, 1.0) + g(circ(0, -30, 48, "#2a2a30") + ell(0, -66, 48, 14, "#e8d8a8") + path("M-44 -44 q-30 -4 -34 20", "none", "#2a2a30", 8), 820, 676, 1.1) + g(ell(0, 0, 50, 12, "#d8d0c0"), 640, 668, 1.0) + g(ell(0, 0, 50, 12, "#d8d0c0"), 1010, 668, 1.0)
    dark = dict(coat="#6a5a48", trousers="#3a3228", hair="#14100e", moust="#14100e", style="short")
    b += man(480, 880, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(30, 70), (90, 100)], **dark) + man(1160, 880, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(30, 70), (90, 100)], **{**dark, "coat": "#5a5a48"})
    b += table(0, 0, 0) if False else ""
    b += maid(1360, 880, 1.4, -1, arm=[(10, 60), (-30, 80)])
    return b


def b3_evening_note():
    b = wall("#8a7a6c", "#7a6a5c", "#3a251c", 640) + window(1120, 110, 260, 340, ("#e0905a", "#f8d890"), rain=False, seed=73, curtain="#6a3040", garden=True) + glow(1250, 280, 460, "#ffb060", .3)
    b += bed(330, 700, 1.0, quilt="#7a5a6a") + frame(520, 150, 180, 140, "#4a5a50") + rug(800, 850, 560, "#5a2a3c")
    b += g(table(0, 0, 360, 140, "#7a5a3a"), 840, 690, 1.0) + lamp(920, 690, .9, "#e0a04a", halo=True)
    b += elena(740, 880, 1.65, 1, sit=True, seat="#4a2e1c", tilt=8, arm=[(20, 60), (60, 70)]) + paper_sheet(822, 640, 60, 80, -14)
    b += rect(0, 0, W, H, "#2a1020", e=op(.1))
    return b


# ---------------------------------------------------------------- XIV
def b3_puppies():
    b = garden_alley("day", seed=81)
    b += rect(260, 560, 8, 0, "#000") + g(path("M-110 0 L-100 -60 L100 -60 L110 0 Z", "#8a6a3a") + rect(-100, -66, 200, 10, "#6a4a28") + path("M-90 -4 Q0 -40 90 -4 Z", "#d8c068"), 1120, 790, 1.0)
    b += b3_puppy(1060, 786, 1.1, 1) + b3_puppy(1160, 786, 1.0, -1, col="#5a4a3a") + fence(940, 1360, 740)
    b += elena(780, 880, 1.7, 1, tilt=6, arm=[(30, 60), (70, 90)]) + insarov(470, 700, .85, 1, arm=[(10, 66), (30, 40)])
    return b


def b3_bench_talk():
    b = garden_alley("day", seed=82)
    b += rect(0, 0, W, H, "#1e3a1a", e=op(.15)) + b3_bench(560, 876, 560)
    b += elena(760, 876, 1.4, 1, sit=True, arm=[(10, 60), (40, 80)]) + insarov(1000, 876, 1.4, -1, sit=True, arm=[(30, 70), (20, 90)])
    b += b3_cap(1040, 876, 0, 1) if False else ""
    return b


def b3_troitsky():
    b = sky("noon") + clouds(83, 4, 80, 280) + hill(470, "#8aa070", 84, 20) + ryefield(470, 85) + b3_monastery(1110, 500, .8)
    b += path("M640 480 L700 480 L1250 900 L-60 900 Z", "#d8c8a0", e=op(.95)) + "".join(ell(420 + i * 60, 800 - i * 8, 30 - i, 6, "#e8dcc0", op(.5)) for i in range(6))
    b += insarov(760, 880, 1.7, 1, arm=[(30, 50), (80, 90)], arm2=[(-14, 62), (-30, 90)]) + b3_cap(760, 880, 1.7, 1)
    b += line(840, 640, 880, 880, "#6a4a2a", 8) + g(rect(-16, -40, 32, 46, "#8a6a3a", 4), 720, 650, 1.3)
    b += b3_far_trees(480, 86, ("#4a6a40", "#5a7a48"), 8)
    return b


def b3_elena_asks():
    b = garden_alley("day", seed=87)
    b += rect(0, 0, W, H, "#1e3a1a", e=op(.2)) + b3_bench(440, 890, 760)
    b += elena(700, 890, 1.85, 1, sit=True, tilt=-4, arm=[(0, 70), (-4, 98)], arm2=[(-6, 58), (14, 98)]) + insarov(1060, 890, 1.85, -1, sit=True, tilt=3, arm=[(40, 70), (80, 40)])
    return b


def b3_bulgaria():
    b = vgrad(0, 0, W, 560, "#7ab0e0", "#f4ead0") + circ(1220, 170, 70, "#fff4c8", op(.9))
    b += path("M0 400 L180 260 L330 340 L520 200 L700 330 L860 250 L1080 380 L0 380 Z", "#8aa0c8") + path("M500 420 L760 240 L980 340 L1240 180 L1460 300 L1600 260 L1600 480 L500 480 Z", "#6a82b0") + path("M900 300 L960 270 L1000 320 Z", "#f4f4fa", e=op(.8))
    b += hill(460, "#6a9a58", 88, 26) + vgrad(0, 500, W, 400, "#5a8a48", "#3a5a30") + path("M-100 640 C300 600 700 700 1200 640 C1400 620 1500 660 1700 640 L1700 720 C1400 760 1200 700 700 780 C300 800 100 740 -100 740 Z", "#4a9ab8")
    for (hx, hy, hs) in ((260, 560, 1.0), (430, 600, 1.2), (150, 640, 1.3), (620, 560, .9)):
        b += g(rect(-60, -50, 120, 50, "#f4eee0") + path("M-76 -50 L0 -112 L76 -50 Z", "#b8482a") + rect(-12, -34, 24, 34, "#6a4a2a") + rect(26, -38, 22, 22, "#4a5a70"), hx, hy, hs)
    b += tree(900, 640, 360, seed=89) + tree(1450, 700, 400, seed=90)
    b += "".join(ell(1000 + (i * 47) % 360, 800 + (i * 29) % 70, 22, 13, "#f4eee0") + circ(1018 + (i * 47) % 360, 794 + (i * 29) % 70, 7, "#3a3028") for i in range(9))
    b += peasant(1340, 840, 1.1, -1, coat="#e8dcc0", arm=[(10, 60), (-10, 100)]) + b3_cap(0, 0, 0, 1) if False else peasant(1340, 840, 1.1, -1, coat="#e8dcc0", arm=[(10, 60), (-10, 100)])
    b += "".join(circ(120 + (i * 83) % 1400, 760 + (i * 37) % 120, 8, "#d83a4a") for i in range(14))
    return b


def b3_insarov_leaves():
    b = garden_alley("dusk", seed=91)
    b += rect(0, 0, W, H, "#e08a50", e=op(.12)) + glow(1200, 520, 500, "#ffb060", .25)
    b += insarov(1040, 700, .85, 1, arm=[(14, 62), (30, 100)]) + b3_cap(1040, 700, .85, 1) + g(rect(-140, -140, 280, 140, "#6a5a48") if False else "", 0, 0)
    b += elena(560, 880, 1.8, 1, tilt=-4, arm=[(0, 70), (-4, 98)], arm2=[(-8, 50), (20, 20)])
    return b


# ---------------------------------------------------------------- XV
def b3_coach(x, y, s=1.0, flip=1, col="#6a3c24"):
    return horse(x + flip * 400 * s, y, s * .95, flip, col) + tarantass(x, y, s, flip)


def b3_departure():
    b = lawn_house(False, "day", 95)
    b += b3_coach(1150, 800, 1.35, -1) if False else ""
    b += horse(720, 860, 1.0, 1, "#7a4a2a") + tarantass(1020, 870, 1.35, 1) if False else ""
    b += tarantass(1150, 860, 1.3, -1) + horse(560, 860, 1.0, -1, "#5a3a2a") + line(760, 800, 900, 770, "#17121a", 8, op(.0))
    b += anna(300, 880, 1.65, 1, arm=[(30, 40), (60, -20)], arm2=[(-6, 58), (20, 20)]) + nikolai(1450, 880, 1.6, -1, arm=[(-14, 66), (-8, 80)], arm2=[(-8, 62), (-30, 80)])
    b += footman(840, 880, 1.45, 1, arm=[(30, 60), (60, 80)]) + b3_hamper(920, 890, 1.0) + page(500, 880, 1.0, 1) + zoya(1000, 880, 1.2, -1)
    return b


def b3_arrive_ruins():
    b = sky("noon") + clouds(96, 3, 60, 200) + hill(470, "#6a8a58", 97, 20) + b3_far_trees(480, 98, n=18) + b3_ruins(800, 640, 1.15)
    b += grass(620, ("#7a9a50", "#4a6a38"), 99, 80) + path("M600 640 L1000 640 L1500 900 L100 900 Z", "#cdb98c", e=op(.8)) + tree(1480, 700, 520, seed=100) + tree(120, 720, 480, seed=101)
    b += tarantass(210, 760, .7, 1) + horse(330, 765, .55, 1, "#5a3a2a")
    b += elena(560, 880, 1.45, 1, arm=[(14, 60), (30, 90)]) + zoya(720, 880, 1.45, 1) + insarov(900, 880, 1.45, 1) + anna(1120, 890, 1.35, 1, arm=[(14, 56), (20, 60)]) + uvar(1260, 890, 1.35, 1) + shubin(380, 890, 1.35, 1) + bersenev(480, 890, 1.35, 1)
    return b


def b3_boat_pond():
    b = sky("noon") + clouds(102, 3, 40, 180) + hill(420, "#4a6a50", 103, 22) + b3_far_trees(430, 104, n=24) + b3_pond(430)
    b += b3_arbour(310, 430, .9) + path("M0 430 C300 400 500 440 700 430 L700 500 C400 520 200 480 0 500 Z", "#7aa058")
    px = lambda f, xx, **k: f(xx, 770, 1.15, **k)
    b += elena(700, 800, 1.25, 1, sit=True, arm=[(10, 60), (30, 90)]) + zoya(830, 800, 1.25, 1, sit=True, arm=[(10, 60), (30, 80)]) + anna(960, 800, 1.2, 1, sit=True, arm=[(20, 40), (40, 20)]) + uvar(1100, 800, 1.2, 1, sit=True)
    b += shubin(560, 800, 1.25, 1, sit=True, arm=[(34, -20), (46, -80)]) + bersenev(420, 800, 1.25, 1, sit=True, arm=[(30, 40), (40, 10)]) + insarov(1250, 800, 1.25, -1, sit=True, arm=[(-30, 60), (-90, 90)])
    b += b3_boat(840, 840, 1.7, "#b83a32") + line(1180, 740, 1420, 880, "#6a4a2a", 10) + line(300, 760, 120, 880, "#6a4a2a", 10)
    b += ell(840, 870, 560, 24, "#ffffff", op(.2)) + spots(105, 12, 560, 880, ["#d8fff0"], 3, 6)
    b += peasant(1440, 650, .0, 1) if False else ""
    return b


def b3_shore_germans():
    b = sky("noon") + clouds(106, 3, 40, 200) + hill(400, "#4a6a50", 107, 22) + b3_far_trees(410, 108, n=26) + b3_pond(420)
    b += g(path("M0 0 L240 0 L220 40 L20 40 Z", "#c8a888") + "", 0, 0, 0) if False else ""
    b += b3_boat(460, 560, .42, "#b83a32") + g(circ(0, -150, 20, SKIN), 0, 0, 0) if False else b3_boat(460, 560, .42, "#b83a32")
    b += path("M0 640 C400 620 1000 650 1600 630 L1600 900 L0 900 Z", "#6a8a48") + tufts(109, 700, 900, 60, "#8aaa5a") + tree(80, 700, 460, seed=110) + tree(1500, 720, 440, seed=111)
    b += b3_arbour(1050, 700, 1.7, "#d8c8a0") + g(table(0, 0, 220, 100, "#a88a5a"), 1050, 790, 1.0)
    shirt = dict(coat="#e8e0d0", trousers="#4a4a52", hair="#c8a060", moust="#c8a060", style="short")
    b += man(560, 880, 1.5, 1, wide=1.3, arm=[(30, -30), (50, -100)], arm2=[(-14, -30), (-20, -100)], **shirt) if False else ""
    b += man(560, 880, 1.5, 1, arm=[(30, -30), (50, -100)], arm2=[(-14, -30), (-20, -100)], coat="#e8e0d0", trousers="#4a4a52", hair="#c8a060", moust="#c8a060", wide=1.3)
    b += man(820, 880, 1.5, 1, arm=[(34, 20), (60, -60)], arm2=[(-8, 62), (4, 112)], coat="#d8d0c0", trousers="#3a3a42", hair="#7a4a2a", beard=("#7a4a2a", 40), wide=1.2)
    b += man(1320, 890, 1.55, -1, arm=[(30, -30), (50, -100)], arm2=[(-14, -30), (-20, -100)], coat="#e8e0d0", trousers="#4a4a52", hair="#5a3a22", wide=1.4)
    b += "".join(g(rect(-8, -34, 16, 30, "#c8a84a", 3), 960 + i * 50, 800, 1.0) for i in range(3))
    return b


def b3_picnic():
    b = sky("noon") + clouds(112, 3, 40, 180) + hill(420, "#6a8a58", 113, 20) + grass(480, ("#7a9a50", "#4a6a38"), 114, 80) + b3_far_trees(450, 115, n=14)
    b += tree(250, 700, 640, seed=116, leaf=("#3a6a34", "#4a7a3a", "#2e5a2a")) + tree(1380, 690, 660, seed=117, leaf=("#3a6a34", "#4a7a3a", "#2e5a2a")) + tree(820, 560, 520, seed=118, leaf=("#4a7a3a", "#5a8a44", "#3a6a34"))
    b += footman(1500, 720, 1.1, -1, arm=[(10, 60), (-20, 90)]) + maid(130, 740, 1.1, 1, arm=[(10, 60), (30, 90)]) + b3_hamper(1420, 740, 1.2)
    S_ = 1.15
    b += bersenev(280, 810, S_, 1, sit=True, arm=[(30, 40), (60, 20)]) + anna(470, 810, S_, 1, sit=True, arm=[(20, 40), (60, 20)]) + uvar(680, 820, S_, 1, sit=True, arm=[(10, 70), (40, 50)])
    b += shubin(980, 810, S_, 1, sit=True, arm=[(40, 40), (90, 30)]) + zoya(1170, 810, S_, -1, sit=True, arm=[(-10, 60), (-30, 70)]) + insarov(1330, 830, S_, -1, sit=True) + elena(870, 830, S_, 1, sit=True) if False else ""
    b += shubin(1030, 810, S_, -1, sit=True, arm=[(-40, 40), (-90, 30)]) + zoya(1200, 810, S_, -1, sit=True, arm=[(-10, 60), (-30, 70)]) + insarov(880, 830, S_, 1, sit=True, arm=[(20, 60), (50, 90)]) + elena(1330, 830, S_, -1, sit=True)
    b += path("M180 840 L1480 840 L1560 900 L100 900 Z", "#f4efe2") + path("M150 830 L1500 830 L1480 846 L170 846 Z", "#e8e0cc") + plate(420, 870, "#b8602c", 1.2) + plate(760, 872, "#b89048", 1.2) + plate(1090, 872, "#a8a060", 1.2) + b3_bottle(600, 868, 1.2) + b3_bottle(950, 870, 1.2, "#6a2a2a") + b3_bottle(1240, 872, 1.2) + g(path("M-40 0 L-30 -36 L30 -36 L40 0 Z", "#a87a4a") + ell(0, -36, 30, 8, "#c89868"), 680, 874, 1.3)
    return b


def b3_evening_view():
    b = vgrad(0, 0, W, 560, "#6a78b0", "#e8a870", "#f6d890") + circ(1120, 500, 80, "#fff0b0", op(.95)) + glow(1120, 500, 500, "#ffcc70", .5) + clouds(120, 4, 100, 260, "#f8c898", .6)
    b += hill(470, "#4a5a48", 121, 24) + b3_far_trees(480, 122, ("#2e4228", "#3a5230", "#223820"), 24)
    b += vgrad(0, 500, W, 220, "#f8c070", "#c88a50") + "".join(line(300 + x, 540 + (x * 7) % 150, 480 + x, 540 + (x * 7) % 150, "#fff0b8", 4, op(.55)) for x in range(0, 1300, 150))
    b += g(rect(-30, -90, 60, 90, "#a0482a") + path("M-40 -90 L0 -150 L40 -90 Z", "#6a2a22"), 1300, 520, 1.0) + b3_arbour(1000, 520, .6, "#d8b080") + g(rect(-30, -90, 60, 90, "#a0482a") + path("M-40 -90 L0 -150 L40 -90 Z", "#6a2a22"), 400, 520, .8)
    b += path("M0 700 C400 650 1000 690 1600 640 L1600 900 L0 900 Z", "#5a7a40") + tufts(123, 720, 900, 60, "#9aba58") + tree(1480, 700, 520, seed=124, leaf=("#2e4a2a", "#3a5a30", "#264022"))
    sc = 1.35
    b += elena(560, 860, sc, 1, arm=[(10, 60), (20, 90)]) + insarov(690, 870, sc, 1, arm=[(10, 70), (20, 100)]) + zoya(380, 860, sc, 1) + shubin(840, 870, sc, 1) + bersenev(960, 880, sc, 1, arm=[(14, 66), (40, 70)]) + uvar(240, 880, sc, 1) + anna(110, 870, sc, 1, arm=[(30, 40), (60, -30)], arm2=[(-8, 60), (10, 90)])
    b += rect(0, 0, W, H, "#e08a40", e=op(.08))
    return b


def b3_lilac_scene(var):
    """The lilac path at evening; var 1: the giant approaches Anna Vasilyevna; var 2: Shubin steps in."""
    b = vgrad(0, 0, W, 560, "#7a84b8", "#f0b878", "#f8dc98") + hill(470, "#5a7050", 130, 22) + b3_far_trees(480, 131, ("#2e4a2a", "#3a5a30", "#264022"), 22)
    b += grass(520, ("#6a8a48", "#3e5a30"), 132, 70) + path("M620 520 L860 520 L1500 900 L-200 900 Z", "#c8b48a", e=op(.9)) + tree(110, 640, 560, seed=133) + tree(1500, 650, 540, seed=134)
    b += b3_bush(1280, 640, 2.0, "#4a6a38", ["#b890d0", "#d8b0e0", "#9a70b8", "#e8d0f0"], seed=135)
    drunk = dict(coat="#6a6a52", trousers="#3a3a42", hair="#c89a5a", moust="#c89a5a", style="short")
    rag = dict(trousers="#3a3a42", hair="#8a5a3a", style="short")
    if var == 1:
        b += man(1000, 780, 1.1, -1, coat="#d8d0c0", wide=1.2, arm=[(30, 40), (40, 20)], **rag) + man(1120, 770, 1.05, -1, coat="#6a7a5a", wide=1.2, arm=[(20, 60), (30, -40)], **rag)
        b += man(850, 880, 1.7, -1, tall=1.1, wide=1.5, tilt=-6, arm=[(34, 40), (30, 90)], arm2=[(-10, 60), (-20, 100)], **drunk)
        b += anna(470, 880, 1.65, 1, arm=[(30, 20), (40, -20)], arm2=[(-4, 40), (10, 0)]) + zoya(250, 870, 1.4, 1, arm=[(10, 50), (30, 20)]) + elena(640, 860, 1.3, 1, tilt=0) + insarov(350, 770, 1.15, 1)
    else:
        b += man(1030, 770, 1.1, -1, coat="#d8d0c0", wide=1.2, arm=[(30, 40), (40, 20)], **rag) + man(1160, 780, 1.05, -1, coat="#6a7a5a", wide=1.2, **rag)
        b += man(900, 880, 1.7, -1, tall=1.1, wide=1.5, tilt=-8, arm=[(-40, 70), (-90, 100)], arm2=[(10, 70), (60, 100)], **drunk)
        b += shubin(600, 880, 1.65, 1, arm=[(34, -20), (60, -70)], arm2=[(-8, 62), (-30, 90)]) + anna(330, 880, 1.45, 1, arm=[(20, 20), (30, -10)]) + insarov(200, 860, 1.4, 1, arm=[(20, 60), (60, 90)]) + zoya(90, 880, 1.25, 1, arm=[(10, 50), (60, 50)]) if False else ""
        b += shubin(620, 880, 1.65, 1, arm=[(34, -20), (60, -70)], arm2=[(-8, 62), (-30, 90)]) + anna(370, 880, 1.45, 1, arm=[(20, 20), (30, -10)]) + insarov(230, 860, 1.4, 1, arm=[(20, 60), (60, 90)]) + zoya(110, 880, 1.2, 1, arm=[(10, 50), (60, 50)])
    return b


def b3_splash():
    b = sky("noon") + hill(400, "#4a6a50", 140, 22) + b3_far_trees(410, 141, n=26) + b3_pond(420) + "".join(ell(900, 640 + i * 6, 120 + i * 40, 18 + i * 6, "none", 'stroke="#e8fff4" stroke-width="4" opacity=".5"') for i in range(4))
    b += b3_boots_up(900, 640, 1.5) + path("M820 640 C840 540 900 540 980 640 C960 610 900 590 820 640 Z", "#f4fffa", e=op(.8)) + "".join(circ(780 + i * 40, 560 - (i % 3) * 40, 12 - i % 4, "#f4fffa", e=op(.8)) for i in range(8))
    b += path("M0 700 C300 720 700 760 1200 740 C1400 730 1500 740 1600 720 L1600 900 L0 900 Z", "#6a8a48") + tufts(142, 760, 900, 60, "#8aaa5a") + tree(100, 760, 520, seed=143) + tree(1490, 740, 480, seed=144)
    b += insarov(560, 860, 1.7, 1, arm=[(30, 70), (40, 110)], arm2=[(-14, 62), (-10, 112)]) + elena(1020, 880, 1.5, -1, arm=[(10, 40), (20, 10)]) + anna(1200, 880, 1.45, -1, arm=[(10, 30), (30, -10)], arm2=[(-4, 40), (10, 0)]) + zoya(1360, 890, 1.3, -1, arm=[(10, 40), (20, 10)])
    return b


def b3_laughter():
    b = sky("dusk") + hill(450, "#5a7050", 150, 22) + b3_far_trees(460, 151, n=14) + grass(520, ("#6a8a48", "#3e5a30"), 152, 60) + b3_ruins(800, 560, .85)
    b += glow(1250, 480, 500, "#ffb060", .25) + tarantass(260, 700, .8, 1) + horse(120, 705, .6, -1, "#5a3a2a") + path("M0 760 L1600 760 L1600 900 L0 900 Z", "#cdb98c", e=op(.7))
    b += uvar(800, 880, 1.8, 1, tilt=10, arm=[(0, 100), (-30, 60)], arm2=[(-14, 80), (10, 100)])
    b += shubin(430, 880, 1.6, 1, tilt=-12, arm=[(20, 70), (40, 100)]) + bersenev(1150, 880, 1.55, -1, tilt=12, arm=[(20, 70), (40, 100)]) + zoya(1000, 870, 1.4, -1, tilt=12, arm=[(14, 60), (20, 40)]) + anna(1360, 880, 1.5, -1, tilt=10, arm=[(14, 60), (30, 80)]) + elena(600, 880, 1.45, 1, tilt=-6) + insarov(1480, 860, 1.5, -1, tilt=6)
    return b


def b3_night_ride():
    b = rect(0, 0, W, H, "#1c1a28") + starsky(160, 60, 560, "#0c1030", "#3a2a40") + moon(1080, 330, 52, .9) + rect(0, 560, W, 80, "#2a3a2a", e=op(.8))
    b += path("M0 520 C400 480 1000 540 1600 500 L1600 640 L0 640 Z", "#3a3a28") + "".join(line(100 + i * 130, 600, 100 + i * 130 + 40, 560, "#b89a48", 4) for i in range(12))
    b += rect(0, 0, W, 90, "#17141e") + rect(0, 640, W, 260, "#2a2430") + rect(0, 560, W, 90, "#201a28")
    b += rect(0, 90, 120, 560, "#17141e") + rect(1480, 90, 120, 560, "#17141e") + rect(700, 90, 80, 470, "#17141e")
    b += glow(800, 520, 520, "#ffc873", .18) + lamp(800, 760, 0.01, "#c8603c", halo=False) if False else glow(800, 560, 520, "#ffc873", .16)
    b += anna(300, 860, 1.5, 1, sit=True, tilt=14, arm=[(10, 56), (20, 70)], arm2=[(-4, 56), (10, 70)]) if False else ""
    b += elena(480, 880, 1.7, 1, sit=True, arm=[(0, 70), (-4, 98)], arm2=[(-6, 58), (14, 98)]) + insarov(1220, 880, 1.65, -1, sit=True, arm=[(40, 70), (60, 100)])
    b += zoya(960, 840, 1.1, -1, sit=True, tilt=-10, arm=[(14, 60), (60, 20)]) if False else ""
    b += rect(0, 770, W, 130, "#17141e", e=op(.8)) + path("M800 620 L840 590 L860 640 Z", "none")
    return b


# ---------------------------------------------------------------- the lists
SCENES_3 = [
    ("XI", 1, "301_unpacking", b3_room_unpack),
    ("XI", 3, "302_dinner_talk", b3_dinner),
    ("XI", 6, "303_dawn_river", b3_dawn_river),
    ("XI", 8, "304_shubin_arrives", b3_shubin_arrives),
    ("XI", 20, "305_moskva_walk", b3_moskva_walk),
    ("XII", 1, "306_shubin_announces", b3_shubin_announces),
    ("XII", 10, "307_first_visit", b3_first_visit),
    ("XII", 12, "308_night_road_home", b3_night_road),
    ("XII", 16, "309_sand_window", b3_sand_window),
    ("XII", 30, "310_shubin_leaves", b3_shubin_leaves),
    ("XIII", 1, "311_bersenev_visits", b3_bersenev_visits),
    ("XIII", 2, "312_vanished", b3_vanished),
    ("XIII", 12, "313_porridge_guests", b3_porridge),
    ("XIII", 27, "314_evening_note", b3_evening_note),
    ("XIV", 1, "315_puppies", b3_puppies),
    ("XIV", 3, "316_bench_talk", b3_bench_talk),
    ("XIV", 16, "317_troitsky_road", b3_troitsky),
    ("XIV", 36, "318_elena_asks", b3_elena_asks),
    ("XIV", 46, "319_bulgaria", b3_bulgaria),
    ("XIV", 52, "320_insarov_leaves", b3_insarov_leaves),
    ("XV", 1, "321_departure", b3_departure),
    ("XV", 2, "322_ruins_arrival", b3_arrive_ruins),
    ("XV", 9, "323_boat_pond", b3_boat_pond),
    ("XV", 10, "324_shore_germans", b3_shore_germans),
    ("XV", 11, "325_picnic", b3_picnic),
    ("XV", 12, "326_evening_view", b3_evening_view),
    ("XV", 13, "327_giant_approaches", lambda: b3_lilac_scene(1)),
    ("XV", 19, "328_shubin_steps_in", lambda: b3_lilac_scene(2)),
    ("XV", 36, "329_splash", b3_splash),
    ("XV", 44, "330_laughter", b3_laughter),
    ("XV", 46, "331_night_ride", b3_night_ride),
]

PART_ART_3 = {"XI": "305_moskva_walk", "XII": "307_first_visit", "XIII": "312_vanished", "XIV": "316_bench_talk", "XV": "323_boat_pond"}

FIGURES_3 = [
    {"part": "XI", "after": 6, "art": "303_dawn_river", "caption": "Insarov by the river at dawn", "caption_ru": "Инсаров на рассвете у реки"},
    {"part": "XII", "after": 17, "art": "309_sand_window", "caption": "Shubin at Bersenev's window by night", "caption_ru": "Шубин ночью под окном Берсенева"},
    {"part": "XIII", "after": 14, "art": "313_porridge_guests", "caption": "The two countrymen and the pot of porridge", "caption_ru": "Двое земляков и горшок каши"},
    {"part": "XIV", "after": 17, "art": "317_troitsky_road", "caption": "The road to Troitsky Posad", "caption_ru": "Дорога в Троицкий посад"},
    {"part": "XIV", "after": 47, "art": "319_bulgaria", "caption": "Bulgaria, as Insarov tells of it", "caption_ru": "Болгария в рассказе Инсарова"},
    {"part": "XV", "after": 4, "art": "322_ruins_arrival", "caption": "The party reaches the castle of Tsaritsyno", "caption_ru": "Компания у замка в Царицыне"},
    {"part": "XV", "after": 12, "art": "325_picnic", "caption": "Dinner on the grass under the old limes", "caption_ru": "Обед на траве под старыми липами"},
    {"part": "XV", "after": 37, "art": "329_splash", "caption": "Insarov and the German by the pond", "caption_ru": "Инсаров и немец у пруда"},
    {"part": "XV", "after": 47, "art": "331_night_ride", "caption": "The drive home by moonlight", "caption_ru": "Возвращение домой при луне"},
]

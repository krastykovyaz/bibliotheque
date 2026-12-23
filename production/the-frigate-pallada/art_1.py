#!/usr/bin/env python3
"""The Frigate Pallada, block 1 (I.1-I.36): the illustrations with people (the no-people ones are in art_1h.py)."""
from fp_common import *

try:
    import art_1h as HK   # (not H: H is the picture height of artlib)
except ImportError:
    HK = None

WOOD = "#6a4628"
DARKW = "#3a2616"


# ---------------------------------------------------------------- helpers
def b1_globe(x, y, s=1.0):
    b = rect(-5, -60, 10, 60, "#4a3320") + ell(0, 0, 40, 9, "#4a3320") + circ(0, -130, 76, "#4f86b8")
    b += path("M-40 -170 C-20 -190 0 -170 -10 -140 C-30 -120 -50 -140 -40 -170 Z", "#7a9a58") + path("M10 -120 C40 -150 62 -120 40 -90 C20 -80 6 -96 10 -120 Z", "#8aa860")
    b += path("M-76 -130 A76 76 0 0 1 76 -130", "none", "#2a4a70", 3, op(.5)) + ell(0, -130, 76, 22, "none", 'stroke="#2a4a70" stroke-width="2" opacity=".5"')
    b += path("M-90 -150 A96 96 0 0 1 60 -214", "none", GOLD, 5) + ell(-22, -160, 18, 30, "#ffffff", op(.18))
    return g(b, x, y, s)


def b1_vision(cx, cy, rx, ry, cid="b1v"):
    """A round window onto the southern sea: sun, palms, blue water."""
    b = f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath><g clip-path="url(#{cid})">'
    b += vgrad(cx - rx, cy - ry, rx * 2, ry * 2, "#4a9ad0", "#f8e0a0", "#fbc878")
    b += sun(cx + rx * .35, cy - ry * .15, 42) + rect(cx - rx, cy + ry * .15, rx * 2, ry, "#2f8fb0")
    for k in range(8):
        b += path(f"M{cx-rx+30+k*rx*.25:.0f} {cy+ry*.3+k%3*20:.0f} q20 -8 40 0", "none", "#d8f0f4", 3, op(.7))
    b += ell(cx - rx * .7, cy + ry * .6, rx * .75, ry * .42, "#e8d090")
    px, py = cx - rx * .6, cy + ry * .3
    b += path(f"M{px} {py} Q{px+10} {py-ry*.5:.0f} {px+22} {py-ry*.8:.0f}", "none", "#4a3320", 9)
    for a in (-1.2, -.4, .3, 1.0, 1.7):
        b += path(f"M{px+22} {py-ry*.8:.0f} q{math.cos(a)*70:.0f} {math.sin(a)*40-20:.0f} {math.cos(a)*100:.0f} {math.sin(a)*50+20:.0f}", "none", "#3f8a4a", 9)
    b += "</g>" + ell(cx, cy, rx, ry, "none", f'stroke="{GOLD}" stroke-width="8"')
    return b


def b1_ward(night=False, skylight=True, port_y=300):
    """The wardroom below deck: panelled wood, a hatch of daylight, a porthole-less long room (no people)."""
    b = rect(0, 0, W, 680, "#7a5230") + "".join(rect(x, 0, 6, 680, "#4a3018", 0, op(.55)) for x in range(0, W, 120))
    b += rect(0, 120, W, 8, "#4a3018") + rect(0, 0, W, 90, "#4a3018")
    for x in range(0, W, 200):
        b += rect(x, 0, 24, 90, "#2e1e10")
    b += vgrad(0, 680, W, 220, "#4a3220", "#241408") + rect(0, 676, W, 10, "#2e1e12")
    if skylight and not night:
        b += path("M560 0 L1040 0 L1160 500 L440 500 Z", "#fff2c8", e=op(.22)) + rect(600, 0, 400, 38, "#e9f0f4") + rect(600, 0, 8, 38, "#4a3018") + rect(996, 0, 8, 38, "#4a3018")
    b += rect(60, 200, 150, 190, "#3a2616", 6) + rect(72, 212, 126, 166, "#8aa6b8") + rect(72, 300, 126, 78, "#2f5f8f") + line(135, 212, 135, 378, "#3a2616", 6)
    b += rect(1380, 200, 150, 190, "#3a2616", 6) + rect(1392, 212, 126, 166, "#8aa6b8") + rect(1392, 300, 126, 78, "#2f5f8f") + line(1455, 212, 1455, 378, "#3a2616", 6)
    return b


def b1_ward_table(x0, x1, y=640, cloth="#e9e2d0"):
    return rect(x0, y, x1 - x0, 16, "#8a6238", 4) + rect(x0 + 6, y + 16, x1 - x0 - 12, 66, cloth, 4) + rect(x0 + 40, y + 82, 18, 100, DARKW) + rect(x1 - 58, y + 82, 18, 100, DARKW)


def b1_bottle(x, y, col="#2e5a3a", s=1.0):
    return g(rect(-9, -60, 18, 60, col, 4) + rect(-4, -84, 8, 26, col) + rect(-9, -40, 18, 14, "#e8dcc0"), x, y, s)


def b1_glass(x, y, tea="#b8702a"):
    return rect(x - 11, y - 30, 22, 30, "#f6f2e6", 3) + rect(x - 9, y - 26, 18, 18, tea) + path(f"M{x-14} {y-30} L{x+14} {y-30}", "none", "#c8a458", 3)


def b1_cigar_smoke(x, y, seed=1):
    r = R(seed)
    return "".join(ell(x + r.uniform(-30, 40) + i * 8, y - i * 28, 24 + i * 4, 12 + i * 2, "#e8e4dc", op(f".{30 - i * 3}")) for i in range(7))


def b1_lantern_hang(x, y):
    return line(x, 0, x, y - 30, "#2e2418", 3) + lantern(x, y, .9)


def b1_hammock(x, y):
    return path(f"M{x-130} {y-20} Q{x} {y+80} {x+130} {y-20}", "#d8d2c0") + path(f"M{x-130} {y-20} L{x-170} {y-120} M{x+130} {y-20} L{x+170} {y-120}", "none", "#4a3320", 4)


def b1_mast_deck(x, y, h=520, w=46):
    return rect(x - w / 2, y - h, w, h, "#4a3320") + rect(x - w / 2 - 6, y - 30, w + 12, 30, "#2e2016") + rect(x - w / 2 - 6, y - 120, w + 12, 10, "#2a1c12", 0, op(.6))


def b1_ice_rigging(x_mast, y_top, y_deck, n=7, ice=True):
    out = ""
    for i in range(n):
        xe = 40 + i * (W - 80) / (n - 1)
        out += line(x_mast, y_top, xe, y_deck, "#4a3a2c", 4) + (line(x_mast, y_top, xe, y_deck, "#dfeaf2", 2, op(.8)) if ice else "")
    return out


def b1_sleet(seed, n, o=.45):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, c = r.uniform(0, W + 80), r.uniform(0, H)
        out += line(a, c, a - 20, c + r.uniform(20, 40), "#f4f8fc", 2, op(f"{r.uniform(.2, o):.2f}"))
        if r.random() < .25: out += circ(r.uniform(0, W), r.uniform(0, H), 3, "#ffffff", op(.8))
    return out


# ---------------------------------------------------------------- scenes
def quiet_room():
    b = wall("#b99468", "#a8845a", floor="#5a3a24", fy=690)
    b += window(1090, 150, 280, 340, sky=("#a8b6c4", "#dce4ea"), rain=False, curtain="#7a3a3a", garden=False)
    b += path("M1090 170 q60 40 -10 120 M1370 170 q-60 40 10 120", "none", "#e6dcc8", 3, op(.4))
    b += rug(560, 790, 520, "#7a2e32")
    b += frame(160, 150, 190, 140, "#55645a") + frame(380, 190, 100, 130, "#6a5a48")
    # the tall draughty door-like wind marks
    b += "".join(path(f"M{1010-i*26} {260+i*16} q-26 -10 -52 0 t-52 0", "none", "#ffffff", 3, op(.5)) for i in range(3))
    # armchair + Goncharov
    b += g(rect(-96, -190, 40, 190, "#6a2a30", 12) + rect(-96, -110, 230, 110, "#7a343a", 14) + rect(100, -140, 40, 140, "#6a2a30", 10), 360, 760, 1.15)
    b += goncharov(360, 770, 1.15, 1, sit=True, coat="#7a4a3a", trousers="#3a3a4a", arm=[(30, 60), (70, 40)], arm2=[(10, 70), (60, 90)], tilt=-4)
    # table with soup tureen and a smoking roast, a bad steaming
    b += table(790, 640, 300, 190)
    b += ell(760, 628, 70, 22, "#e6ddc8") + path("M700 628 q60 -78 120 0 Z", "#b8c4cc") + circ(760, 570, 10, "#8a8a92")
    b += plate(900, 624, "#5a2a1a", .9) + path("M890 600 q-10 -26 4 -48 q10 -20 -4 -40", "none", "#bbb", 5, op(.5))
    b += path("M770 556 q-14 -30 8 -50 q10 -16 0 -34", "none", "#ccc", 5, op(.5))
    # fly
    b += circ(640, 290, 6, INK) + ell(634, 283, 8, 4, "#ffffff", op(.6)) + ell(646, 283, 8, 4, "#ffffff", op(.6)) + path("M650 296 q40 -50 90 -20 t60 -50", "none", "#7a5a3a", 2, op(.6))
    # two worried friends on the right
    b += englishwoman(1160, 830, 1.1, -1, dress="#4a6a5a", arm=[(-18, 60), (-40, 90)])
    b += man(1290, 830, 1.15, -1, coat="#4a4a58", trousers="#2a2a34", hair="#6a5a46", style="short", moust="#6a5a46", arm=[(24, 36), (40, -10)], arm2=[(-10, 60), (10, 90)])
    return b


def dreamer_globe():
    b = rect(0, 0, W, 700, "#3d3a52") + "".join(rect(x, 0, 12, 700, "#47445f", 0, op(.6)) for x in range(30, W, 100))
    b += vgrad(0, 700, W, 200, "#4a3220", "#1e1210") + rect(0, 696, W, 10, "#241810")
    # shelves of travel books
    b += rect(60, 120, 330, 12, DARKW) + rect(60, 280, 330, 12, DARKW)
    cols = ["#8a3a3a", "#3a5a8a", "#6a7a3a", "#a8803a", "#5a3a6a", "#3a7a7a"]
    b += "".join(rect(70 + i * 24, 40 + (i % 3) * 6, 20, 80 - (i % 3) * 6, cols[i % 6]) for i in range(13))
    b += "".join(rect(70 + i * 22, 200 + (i % 2) * 8, 18, 80 - (i % 2) * 8, cols[(i + 2) % 6]) for i in range(14))
    # dream vision
    b += b1_vision(1240, 290, 270, 200, "b1vis1")
    b += circ(780, 500, 22, "#ffffff", op(.7)) + circ(740, 550, 13, "#ffffff", op(.6)) + circ(830, 450, 11, "#ffffff", op(.5))
    # table, lamp, map
    b += rect(430, 640, 900, 24, "#5a3a22", 6) + rect(470, 664, 24, 140, DARKW) + rect(1270, 664, 24, 140, DARKW)
    b += path("M520 636 L760 626 L800 600 L560 610 Z", "#e8dcb8") + path("M590 618 q40 -10 90 -4", "none", "#7a5a3a", 3) + path("M600 624 q30 -20 120 -12", "none", "#a8483a", 3)
    b += b1_globe(930, 640, 1.15) + lamp(1250, 640, .9)
    b += goncharov(660, 830, 1.2, 1, arm=[(30, 50), (80, 80)], arm2=[(30, 80), (70, 110)], tilt=-5)
    return b


def two_lives():
    b = rect(0, 0, 820, 900, "#6a665c") + rect(820, 0, 780, 900, "#bfe0f0")
    # left: the office
    b += rect(0, 0, 820, 640, "#7a766a") + vgrad(0, 640, 820, 260, "#4a3a2a", "#241810")
    b += window(90, 140, 220, 290, sky=("#8a949c", "#c4ccd0"), rain=False, curtain=None, garden=False) + "".join(circ(100 + (i * 37) % 200, 160 + (i * 53) % 220, 4, "#fff", op(.8)) for i in range(12))
    b += rect(380, 600, 440, 20, "#5a3a22", 4) + rect(400, 620, 22, 160, DARKW) + rect(780, 620, 22, 100, DARKW)
    b += "".join(rect(470 + i * 12, 560 - i % 2 * 6, 28, 40 + i % 2 * 6, ["#8a3a3a", "#4a5a7a", "#7a7a3a"][i % 3]) for i in range(6))
    b += rect(430, 566, 70, 36, "#e8e0cc") + rect(660, 582, 90, 18, "#e8e0cc") + line(700, 584, 740, 540, "#2a2a30", 3)
    b += rect(180, 440, 130, 70, "#e6dcc4") + line(190, 462, 290, 462, "#8a7a5a", 3) + line(190, 480, 270, 480, "#8a7a5a", 3)
    b += goncharov(600, 742, 1.08, 1, sit=True, coat="#3a3a48", trousers="#2a2a34", arm=[(24, 70), (70, 60)], arm2=[(10, 70), (40, 80)], tilt=6, seat="#4a3828")
    # right: the sea, bright
    b += b1_vision(1200, 400, 340, 300, "b1vis2")
    b += g(frigate(0, 0, .55, 1, sails=True), 1200, 560) + circ(930, 190, 10, "#fff", op(.8))
    b += path("M820 0 L820 900", "none", GOLD, 6, op(.8)) + vgrad(780, 0, 40, 900, "#00000000", "#0000002a", "#00000000")
    return b


def wardroom_wind():
    b = b1_ward(skylight=True)
    # swinging lantern
    b += b1_lantern_hang(430, 190) + b1_lantern_hang(1170, 190)
    b += b1_ward_table(480, 1120)
    b += b1_bottle(900, 640) + b1_glass(780, 640) + b1_glass(840, 640, "#d8b040") + plate(700, 636, "#c8883a", .6)
    # Goncharov, ill at ease, on the left, hand at cheek
    b += goncharov(420, 760, 1.15, 1, sit=True, arm=[(30, 40), (50, -30)], arm2=[(0, 70), (50, 70)], tilt=-8, seat="#4a3018")
    b += officer(1160, 760, 1.15, -1, sit=True, arm=[(0, 70), (-40, 40)], arm2=[(10, 70), (30, 40)], seat="#4a3018")
    b += baron(1330, 840, 1.2, -1, arm=[(14, 60), (-40, 50)], arm2=[(10, 70), (-20, 60)])
    b += officer(250, 840, 1.2, 1, hair="#3a2a1c", moust=None, arm=[(24, 50), (60, 20)]) if False else ""
    # sounds of the wind: wavy lines near porthole and ropes
    b += "".join(path(f"M{1360-i*70} {150+i*14} q18 -14 36 0 t36 0", "none", "#f4f4f6", 3, op(.4)) for i in range(2))
    return b


def down_the_hold():
    b = rect(0, 0, W, 400, "#9aa4ae") + vgrad(0, 0, W, 400, "#8a96a2", "#c8d0d6")
    b += rect(1180, 0, 40, 380, "#4a3320") + line(1200, 20, 700, 380, "#4a3a2c", 5) + line(1200, 20, 1560, 380, "#4a3a2c", 5) + line(1200, 80, 840, 380, "#4a3a2c", 4)
    b += rect(0, 380, W, 40, "#9a7448") + "".join(line(x, 380, x - 30, 420, "#5a3a22", 2) for x in range(40, W, 90))
    # cross-section of the hold
    b += rect(0, 420, W, 480, "#1a1410") + rect(0, 420, W, 14, "#3a2a18")
    b += glow(560, 640, 360, "#ffb858", .5)
    b += rect(520, 380, 150, 46, "#0e0a08") + rect(498, 372, 14, 54, "#3a2a18") + rect(678, 372, 14, 54, "#3a2a18")
    # ladder
    for i in range(7):
        b += rect(590 + 20, 430 + i * 60, 90, 8, "#6a4a2a")
    b += rect(610, 420, 8, 440, "#6a4a2a") + rect(700, 420, 8, 440, "#6a4a2a")
    # barrels, cables, a cannon in the dark
    for bx, by in ((170, 780), (260, 800), (215, 690), (1040, 790), (1150, 770), (1320, 800)):
        b += ell(bx, by, 52, 66, "#6a4628") + line(bx - 52, by - 20, bx + 52, by - 20, "#2a1a10", 6) + line(bx - 52, by + 20, bx + 52, by + 20, "#2a1a10", 6)
    b += ell(900, 810, 110, 34, "#3a2a1c") + ell(900, 790, 90, 28, "#4a3a2c") + ell(900, 770, 70, 22, "#5a4a3a")
    b += path("M60 600 L440 560 L450 600 L70 650 Z", "#2e2e34") + circ(450, 580, 22, "#2e2e34")
    b += lantern(640, 560, .8)
    b += goncharov(400, 390, .98, 1, arm=[(30, 60), (70, 130)], arm2=[(10, 80), (40, 140)], tilt=12)
    b += sailor(900, 410, 1.0, -1, arm=[(20, 50), (-40, 20)])
    return b


def officers_welcome():
    b = b1_ward(skylight=True)
    b += b1_lantern_hang(800, 190)
    b += b1_ward_table(1030, 1500)
    b += plate(1150, 636, "#c8883a", .8) + plate(1260, 634, "#a8b878", .8) + b1_bottle(1370, 640) + b1_glass(1420, 640)
    # luggage
    b += rect(80, 700, 190, 100, "#6a4a2a", 8) + rect(80, 700, 190, 14, "#3a2616") + rect(150, 640, 120, 66, "#8a6a3a", 8) + line(80, 750, 270, 750, "#3a2616", 5)
    b += goncharov(300, 830, 1.25, 1, arm=[(28, 66), (60, 120)], arm2=[(0, 80), (30, 120)])
    b += baron(610, 840, 1.25, -1, arm=[(30, 40), (70, 20)])
    b += officer(780, 830, 1.2, -1, hair="#2a1c10", arm=[(30, 40), (66, -20)], moust="#2a1c10") if False else ""
    b += officer(780, 840, 1.2, -1, hair="#3a2a1c", moust=None, arm=[(20, 60), (60, 30)])
    b += officer(940, 840, 1.25, -1, hair="#7a5a30", moust="#7a5a30", arm=[(30, 50), (80, 30)], arm2=[(0, 80), (20, 120)])
    return b


def evening_tea():
    b = b1_ward(night=True)
    b += rect(0, 0, W, H, "#1a0e18", 0, op(.35))
    b += glow(800, 330, 600, "#ffb85a", .45)
    b += b1_lantern_hang(560, 200) + b1_lantern_hang(1050, 200)
    b += b1_hammock(250, 470)
    b += b1_ward_table(500, 1120, 650)
    b += "".join(b1_glass(620 + i * 90, 650) for i in range(4)) + samovar(840, 650, .55) + b1_cigar_smoke(1020, 520, 3) + b1_cigar_smoke(560, 540, 5)
    b += goncharov(520, 770, 1.15, 1, sit=True, arm=[(20, 70), (60, 60)], arm2=[(10, 70), (40, 50)], seat="#4a3018")
    b += ded(1110, 770, 1.15, -1, sit=True, arm=[(10, 60), (-30, 20)], seat="#4a3018")
    b += baron(1350, 850, 1.2, -1, arm=[(20, 60), (-30, 20)])
    b += faddeev(240, 850, 1.2, 1, arm=[(30, 40), (70, -50)], arm2=[(10, 60), (70, 0)])
    return b


def icy_baltic():
    b = sky_day("#6a6a70", "#a8a8a8", 470) + "".join(cloud(x, y, 1.6, "#8a8a90", .9) for x, y in ((200, 120), (700, 90), (1200, 130), (1500, 70)))
    b += sea(430, "#b09a50", "#6a5a30", seed=2, waves=46, foam="#f4f0dc") + hill(480, "#a08a46", 4, 12)
    b += b1_mast_deck(800, 800, 700, 52)
    b += deck(horizon=470, wood="#7a5c3a", sea_col=("#b09a50", "#6a5a30"))[0:0]
    b += rect(0, 590, W, 310, "#6a4e30") + "".join(line(800 + (i - 5) * 30, 590, 800 + (i - 5) * 190, H, "#3a2818", 3, op(.5)) for i in range(-8, 18))
    b += rect(0, 560, W, 22, "#3a2818") + "".join(rect(x, 560, 8, 40, "#3a2818") for x in range(30, W, 120))
    b += b1_ice_rigging(800, 50, 560, 9) + b1_mast_deck(800, 800, 720, 52)
    b += frigate_bow_spray()
    b += rect(470, 170, 660, 16, "#3a2a1c") + path("M480 186 Q800 250 1120 186 L1100 200 Q800 262 500 200 Z", "#dfe8f0", e=op(.9)) + line(470, 178, 1130, 178, "#e8f0f6", 3, op(.8))
    for x, y, s_, f, t in ((520, 830, 1.2, 1, 10), (610, 845, 1.28, 1, 8), (700, 805, 1.05, 1, 12), (1010, 810, 1.05, -1, 12), (1110, 845, 1.28, -1, 8), (1200, 830, 1.2, -1, 10)):
        b += sailor(x, y, s_, f, coat="#8a8478", trousers="#4a4a52", shirt="#6a6a72", arm=[(8, 70), (-24, 56)], arm2=[(-4, 70), (-30, 60)], tilt=t * f)
    b += b1_big_wave()
    b += unkovsky(1450, 835, 1.2, -1, arm=[(10, 60), (-10, 50)], arm2=[(10, 60), (-14, 40)])
    b += b1_sleet(5, 260)
    return b


def b1_big_wave():
    return path("M0 560 Q120 470 240 540 Q300 500 360 566 L0 600 Z", "#c8b878") + path("M1600 560 Q1480 480 1380 540 L1380 600 L1600 600 Z", "#c8b878") + ell(130, 520, 80, 20, "#f4f0dc", op(.7))


def frigate_bow_spray():
    return "".join(ell(x, 566, 50, 12, "#f4f8fc", op(.6)) for x in (150, 1500)) + ""


def mess_by_whistle():
    b = rect(0, 0, W, 660, "#4a3420") + rect(0, 0, W, 130, "#2a1c10") + "".join(rect(x, 0, 30, 140, "#1c120a") for x in range(0, W, 260))
    b += vgrad(0, 660, W, 240, "#4a3420", "#1a1008")
    # gun ports with daylight and black cannons
    for x in (150, 700, 1250):
        b += rect(x, 220, 200, 170, "#c8d4dc") + rect(x, 220, 200, 70, "#a8b8c4") + rect(x, 330, 200, 60, "#2f5f8f", 0) + rect(x - 10, 214, 220, 10, "#1c120a") + rect(x - 10, 390, 220, 10, "#1c120a")
        b += ell(x + 100, 470, 100, 30, "#1c1c22") + rect(x + 30, 440, 170, 44, "#22222a", 14) + circ(x + 14, 470, 28, "#1a1a20")
    # hanging bowls
    for x in (480, 830, 1180):
        b += line(x, 130, x, 520, "#2a1c10", 4) + path(f"M{x-70} 520 Q{x} 600 {x+70} 520 Z", "#8a6a38") + ell(x, 520, 70, 14, "#5a3a18") + ell(x, 518, 58, 10, "#b87a3a") + path(f"M{x-20} 508 q-10 -24 4 -40", "none", "#fff", 4, op(.5))
    b += rect(330, 640, 940, 16, "#8a6238", 4) + rect(350, 656, 40, 130, DARKW) + rect(1210, 656, 40, 130, DARKW)
    b += "".join(plate(420 + i * 150, 632, "#a8703a", .55) for i in range(6))
    for x, f in ((300, 1), (520, 1), (1330, -1), (1110, -1)):
        b += sailor(x, 770, 1.12, f, sit=True, arm=[(20, 70), (60, 60)], arm2=[(10, 70), (40, 50)], coat="#e8e8ec", shirt="#3f5f9a", seat="#5a3a1c")
    b += sailor(810, 800, 1.2, 1, arm=[(20, 40), (60, -50)]) + circ(860, 640, 5, GOLD)
    b += g(path("M0 0 L24 -4", "none", GOLD, 6) + circ(30, -5, 8, GOLD), 820, 690)
    return b


def cabin_cholera():
    b = rect(0, 0, W, H, "#1a120c") + g(cabin(wall_col="#7a5a3a", floor="#3a2618", window_sea=False), -130, -70, 1.18)
    inner = ""
    inner += rect(1080, 150, 250, 230, "#3a2616", 6) + circ(1205, 265, 96, "#8a9aa8") + path("M1110 330 Q1205 270 1300 330 L1300 360 L1110 360 Z", "#4a6a8a") + circ(1205, 265, 96, "none", 'stroke="#2e1e12" stroke-width="12"')
    inner += rect(120, 580, 760, 36, "#5a3a22", 6) + rect(130, 616, 22, 170, DARKW) + rect(850, 616, 22, 170, DARKW)
    inner += path("M150 590 L850 590 L850 520 C700 500 400 540 150 530 Z", "#e8e4dc") + path("M170 560 C400 480 700 500 850 540 L850 590 L170 590 Z", "#5a6a8a")
    inner += ell(220, 540, 70, 28, "#f6f2e8") + head(240, 520, "#4a3322", "short", None, None, 0)
    inner += path("M240 570 q-30 10 -10 30", "none", SKIN, 14) + circ(264, 548, 10, SKIN)
    inner += glow(600, 330, 300, "#ffb868", .25)
    inner += faddeev(1010, 820, 1.2, -1, arm=[(-20, 60), (-50, 50)], arm2=[(-10, 70), (-30, 20)])
    inner += cup(940, 560, 1.0) + path("M930 530 q-10 -20 4 -34", "none", "#fff", 4, op(.6))
    b += f'<g transform="rotate(-3 800 450)">{inner}</g>'
    b += rain(8, 40, .25, "#a8b8c8")
    return b


def danish_coast_deck():
    b = sky_day("#6aa8d4", "#e4f0f4", 470) + cloud(300, 110, 1.4) + cloud(1050, 170, 1.8) + cloud(1450, 80, 1.1) + sun(1250, 200, 54)
    b += sea(430, "#3a8aa8", "#1c4a72", seed=9, waves=40)
    # low Danish coast with church and white houses
    b += hill(446, "#5a8a58", 4, 8) + "".join(rect(x, 400 + (i * 7) % 12, 26, 28, "#f0e8d8") + path(f"M{x-4} {400+(i*7)%12} L{x+13} {384+(i*7)%12} L{x+30} {400+(i*7)%12} Z", "#a8483a") for i, x in enumerate(range(90, 780, 80)))
    b += rect(820, 350, 28, 80, "#f0e8d8") + path("M816 352 L834 316 L852 352 Z", "#4a6a5a") + rect(1000, 420, 120, 20, "#4a7a50")
    b += "".join(distant_ship(x, y, s) for x, y, s in ((1250, 440, .26), (1450, 448, .36)))
    b += rect(0, 590, W, 310, "#8a6a40") + "".join(line(800 + (i - 5) * 30, 590, 800 + (i - 5) * 190, H, "#5a3a22", 3, op(.5)) for i in range(-8, 18))
    b += rect(0, 560, W, 22, "#4a3320") + "".join(rect(x, 560, 8, 40, "#4a3320") for x in range(30, W, 120))
    b += g(rect(-3, -240, 6, 240, "#3a2a1c") + line(0, -240, -240, 0, "#3a2a1c", 3) + line(0, -240, 240, 0, "#3a2a1c", 3), 180, 590)
    b += goncharov(760, 820, 1.3, 1, arm=[(14, 60), (40, 100)], arm2=[(-10, 60), (-6, 110)])
    b += baron(1030, 790, 1.15, -1, arm=[(20, 50), (-30, 20)]) + sailor(1250, 780, 1.1, -1, arm=[(20, 40), (-20, -10)]) + sailor(480, 790, 1.1, 1, arm=[(20, 40), (40, -70)])
    return b


def night_lookout():
    b = sky_night(520, 6, 90) + moon(380, 130, 40) + sea(500, "#1c2a4a", "#0a1226", seed=3, waves=36, foam="#9ab0d0")
    # lights of merchantmen
    for x, y, s in ((460, 478, 1.0), (700, 486, 1.3), (1100, 480, 1.1), (1300, 490, 1.5)):
        b += glow(x, y, 50 * s, "#ffd890", .8) + circ(x, y, 5 * s, "#fff2c0") + circ(x + 28 * s, y + 8 * s, 4 * s, "#e84a4a") + path(f"M{x-40*s:.0f} {y+20} Q{x} {y+34} {x+50*s:.0f} {y+20}", "none", "#ffd890", 3, op(.25))
    b += rect(0, 640, W, 260, "#3a2a1c") + "".join(line(800 + (i - 5) * 30, 640, 800 + (i - 5) * 210, H, "#1c120a", 3, op(.6)) for i in range(-8, 18))
    b += rect(0, 600, W, 24, "#2a1c10") + "".join(rect(x, 600, 8, 46, "#2a1c10") for x in range(30, W, 130))
    b += g(rect(-3, -300, 6, 300, "#1c120a") + line(0, -300, -300, 0, "#1c120a", 3) + line(0, -300, 300, 0, "#1c120a", 3), 1380, 640)
    b += lantern(240, 760, 1.2) + rect(220, 760, 40, 10, "#2e2418", 0, op(0))
    b += ded(560, 840, 1.3, 1, arm=[(30, 40), (86, -34)], arm2=[(0, 70), (20, 100)], coat="#1a2a3a", trousers="#12141c")
    b += line(640, 560, 760, 540, "#6a5030", 10)
    b += baron(900, 830, 1.25, 1, arm=[(30, 40), (70, 10)], coat="#1a2a3a", trousers="#12141c")
    b += sailor(1180, 850, 1.3, -1, arm=[(20, 30), (-20, -40)], coat="#aab4c8", trousers="#a8b0b8", shirt="#3a4a6a")
    b += sailor(300, 850, 1.3, 1, arm=[(20, 50), (60, 20)], coat="#aab4c8", trousers="#a8b0b8", shirt="#3a4a6a")
    return b


def _hk(name):
    return getattr(HK, name, None) or (lambda: (_ for _ in ()).throw(RuntimeError(f"art_1h.{name} is not written yet")))


def lost_letters(): return _hk("lost_letters")()
def sea_beckons(): return _hk("sea_beckons")()
def travel_writer_desk(): return _hk("travel_writer_desk")()
def steamer_poetry(): return _hk("steamer_poetry")()
def frigate_leaves_kronstadt(): return _hk("frigate_leaves_kronstadt")()
def gotland_rock(): return _hk("gotland_rock")()
def sound_kronborg(): return _hk("sound_kronborg")()


SCENES_1 = [
    ("I", 1, "101_lost_letters", lost_letters),
    ("I", 2, "102_quiet_room", quiet_room),
    ("I", 3, "103_dreamer_globe", dreamer_globe),
    ("I", 7, "104_two_lives", two_lives),
    ("I", 9, "105_sea_beckons", sea_beckons),
    ("I", 12, "106_travel_writer_desk", travel_writer_desk),
    ("I", 14, "107_steamer_poetry", steamer_poetry),
    ("I", 16, "108_frigate_leaves_kronstadt", frigate_leaves_kronstadt),
    ("I", 18, "109_wardroom_wind", wardroom_wind),
    ("I", 19, "110_down_the_hold", down_the_hold),
    ("I", 23, "111_officers_welcome", officers_welcome),
    ("I", 26, "112_evening_tea", evening_tea),
    ("I", 28, "113_icy_baltic", icy_baltic),
    ("I", 29, "114_gotland_rock", gotland_rock),
    ("I", 30, "115_mess_by_whistle", mess_by_whistle),
    ("I", 32, "116_cabin_cholera", cabin_cholera),
    ("I", 33, "117_danish_coast_deck", danish_coast_deck),
    ("I", 34, "118_sound_kronborg", sound_kronborg),
    ("I", 35, "119_night_lookout", night_lookout),
]

PART_ART_1 = {"I": "108_frigate_leaves_kronstadt"}

FIGURES_1 = [
    {"part": "I", "after": 6, "art": "103_dreamer_globe", "caption": "A dreamer over a globe: Brazil and India", "caption_ru": "Мечтатель над глобусом: Бразилия и Индия"},
    {"part": "I", "after": 18, "art": "109_wardroom_wind", "caption": "In the wardroom, listening to the wind", "caption_ru": "В кают-компании, под свист ветра"},
    {"part": "I", "after": 27, "art": "112_evening_tea", "caption": "Evening tea in the wardroom", "caption_ru": "Вечерний чай в кают-компании"},
    {"part": "I", "after": 33, "art": "117_danish_coast_deck", "caption": "On the deck, off the coast of Denmark", "caption_ru": "На палубе у берегов Дании"},
]

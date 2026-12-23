#!/usr/bin/env python3
"""art_08.py: pictures for chapters XXXIX-XLII of A Nest of Gentlefolk (Varvara Pavlovna at the Kalitins', Lavretsky's pain, the parting with Liza)."""
from artbase import *

MAUVE = "#9a7aa8"
PLUM = "#7a2a4a"


def squash(inner, x, y, sx=1.0, sy=1.0):
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({sx} {sy})">{inner}</g>'


def door(x, y, w=190, h=470, col="#4a2e1c", lit=None):
    b = rect(x - 14, y - h - 14, w + 28, h + 14, "#2a1a14", 4)
    b += rect(x, y - h, w, h, lit or col)
    if not lit:
        b += rect(x + 22, y - h + 30, w - 44, h * .4, "#00000030", 4) + rect(x + 22, y - h * .5, w - 44, h * .42, "#00000030", 4) + circ(x + w - 22, y - h * .45, 8, GOLD)
    return b


def armchair(x, y, s=1.0, col="#6a2a34", flip=1):
    return g(rect(-70, -110, 140, 30, col, 10) + rect(-82, -170, 28, 170, col, 12) + rect(54, -140, 28, 140, col, 12) + rect(-64, -240, 110, 140, col, 22) + rect(-52, -100, 104, 90, "#7e3a44", 10), x, y, s, flip)


def stool(x, y, s=1.0, col="#6a2a34"):
    return g(rect(-40, -64, 80, 18, col, 8) + rect(-34, -50, 8, 50, "#2a1a14") + rect(26, -50, 8, 50, "#2a1a14"), x, y, s)


def cardtable(x, y, w=380):
    return ell(x, y, w / 2, 40, "#2e5a3c") + path(f"M{x-w/2} {y} L{x-w/2+20} {y+150} L{x+w/2-20} {y+150} L{x+w/2} {y} Z", "#244a30") + rect(x - w / 2 + 10, y + 140, 18, 120, "#2a1a14") + rect(x + w / 2 - 28, y + 140, 18, 120, "#2a1a14") \
        + "".join(rect(x - 70 + i * 36, y - 12 + (i % 2) * 8, 26, 18, "#f4efe2", 2, f'transform="rotate({i*9-20} {x-60+i*36} {y})"') for i in range(4))


def room_day(seed=3, wx=1090, rugc="#5a2a3c", wallc=("#9a8e70", "#8a7e60"), curtain="#6a3040"):
    return wallroom(wallc[0], wallc[1], False, False, True, seed, rugc, curtain, wx)


def room_night(seed=3, wx=1090):
    return wallroom("#7a6e58", "#6a5e48", True, True, True, seed, "#4a2230", "#4a2430", wx)


def dust(seed, y, n=10, col="#d8c8a0", x0=0, x1=W):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), y + r.uniform(-30, 40), r.uniform(60, 130), r.uniform(18, 40), col, op(f"{r.uniform(.2, .45):.2f}")) for _ in range(n))


def handkerchief(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path("M-18 -10 L16 -14 L20 12 L-14 16 Z", "#f6f2ea", "#cfc8b8", 2) + "</g>"


def icon_corner(x, y, s=1.0, lamp_o=.55):
    return glow(x + 40 * s, y + 40 * s, 200 * s, "#ffb050", lamp_o) + g(rect(0, 0, 80, 110, "#8a5a2a", 4) + rect(8, 8, 64, 94, "#2e2418") + ell(40, 40, 18, 20, "#d8b86a") + rect(24, 62, 32, 36, "#9a2a2a") + rect(-8, 120, 96, 8, "#4a2e1c")
                                                                  + line(40, 118, 40, 140, "#6a5a3a", 3) + path("M40 128 C48 146 44 156 40 156 C36 156 32 146 40 128 Z", "#ffd04a"), x, y, s)


def cat_asleep(x, y, s=1.0):
    return g(ell(0, -18, 36, 20, "#5a5a60") + circ(30, -22, 15, "#5a5a60") + path("M24 -34 l4 -14 l8 12 Z M34 -32 l8 -12 l4 14 Z", "#5a5a60") + path("M-34 -16 C-60 -10 -56 6 -30 4", "none", "#5a5a60", 8), x, y, s)


# ---------------------------------------------------------------- XXXIX
def drawing_room_arrival():
    b = room_day(31, 1100) + door(130, 650, 170, 440)
    b += armchair(1010, 830, 1.7, "#6a3a44", -1) + marya(1010, 830, 1.5, -1, sit=True, arm=[(-30, 70), (-70, 90)], tilt=-3)
    b += squash(varvara(0, 0, 1.5, 1, dress="#6a2e50", tilt=14, arm=[(40, 80), (118, 112)], arm2=[(0, 70), (20, 110)]), 560, 840, 1.0, .82)
    b += ell(560, 842, 150, 14, "#000", op(.25)) + page(180, 650, 1.0, 1)
    return b


def varvara_asks_pardon():
    b = room_day(32, 760, "#4a2230", ("#a6987a", "#968868"), "#5a2a38")
    b += sofa(700, 840, 760, "#5a2e34")
    b += marya(520, 800, 1.9, 1, sit=True, arm=[(30, 60), (70, 90)]) + varvara(960, 800, 1.9, -1, sit=True, tilt=8, dress="#6a2e50", arm=[(-20, 70), (-60, 110)], arm2=[(0, 60), (-10, 100)])
    b += glow(800, 300, 500, "#fff2cc", .22)
    return b


def mantilla_chat():
    b = room_day(33, 150) + sofa(1000, 800, 520, "#5a2e34")
    b += marya(1180, 790, 1.8, -1, sit=True, arm=[(-40, 70), (-90, 60)], tilt=-4)
    b += varvara(620, 840, 1.8, 1, dress="#7a2a4a", tilt=4, arm=[(60, 50), (150, 80)], arm2=[(40, 70), (140, 110)])
    # the black lace mantilla held between them
    b += path("M880 520 C920 560 960 640 930 700 C890 690 860 650 800 640 C830 600 850 560 880 520 Z", "#1c1620") + path("M820 640 q20 20 50 8 M850 600 q24 14 52 0", "none", "#6a5a78", 3)
    return b


def gedeonovsky_gossip():
    b = room_day(34, 1140) + door(1330, 650, 170, 440)
    b += sofa(1020, 830, 400, "#5a2e34") + marya(1020, 800, 1.5, -1, sit=True, arm=[(-30, 60), (-60, 50)], tilt=-6)
    b += varvara(740, 860, 1.6, -1, dress="#7a2a4a", arm=[(-50, 40), (-110, 20)], arm2=[(-60, 60), (-120, 70)]) + gedeon(430, 880, 1.6, 1, tilt=10, arm=[(30, 70), (60, 120)], arm2=[(10, 80), (40, 130)])
    b += page(1380, 650, 1.1, -1)
    return b


def liza_meets_varvara():
    b = room_day(35, 760) + g(rect(-6, -300, 12, 300, "#3a2616") + rect(-70, -330, 140, 12, "#3a2616"), 520, 800, 1.0) + embroidery_frame(520, 500)
    b += liza(430, 870, 1.8, 1, sit=True, seat="#4a2e1c", dress="#8c8aa0", arm=[(60, 60), (110, 90)])
    b += varvara(820, 880, 1.8, -1, dress="#7a2a4a", tilt=-5, arm=[(-70, 60), (-130, 100)])
    b += marya(1350, 700, 1.1, -1, sit=True, arm=[(-20, 60), (-40, 80)]) + gedeon(1200, 720, 1.1, -1, arm=[(-10, 70), (-20, 110)])
    return b


def gloves_off():
    b = room_day(36, 1180) + g(piano(0, 0, 1.0), 300, 720, 1.5)
    b += varvara(700, 880, 1.9, -1, dress="#7a2a4a", arm=[(-30, 50), (-50, 20)], arm2=[(-10, 70), (-60, 60)])
    b += path("M610 520 q-24 -20 -10 -50 q26 10 22 40 Z", "#9a7ac0", e=op(.9)) + marya(1230, 830, 1.2, -1, sit=True, seat="#6a3a44", arm=[(-30, 60), (-60, 50)])
    b += liza(1450, 880, 1.2, -1, sit=True, seat="#4a2e1c") + embroidery_frame(1350, 640)
    return b


def varvara_at_piano():
    b = room_day(37, 1180) + g(piano(0, 0, 1.0), 640, 760, 1.6) + stool(250, 760, 1.6)
    b += varvara(240, 770, 1.7, 1, dress="#7a2a4a", sit=True, tilt=-4, arm=[(70, 50), (150, 90)], arm2=[(50, 70), (140, 110)])
    b += marya(1160, 830, 1.5, -1, sit=True, seat="#6a3a44", arm=[(-30, 40), (-40, 10)], arm2=[(-20, 40), (-40, 10)]) + gedeon(1400, 880, 1.6, -1, tilt=-6, arm=[(-30, 30), (-50, -10)])
    return b


def dinner_stone_marfa():
    b = room_night(38, 1150) + glow(800, 400, 600, "#ffc873", .3)
    b += marfa(300, 760, 1.5, 1, sit=True, dress="#6a6a74", tilt=-2, arm=[(30, 80), (60, 120)], arm2=[(10, 80), (40, 120)])
    b += liza(500, 760, 1.5, 1, sit=True, arm=[(30, 80), (70, 120)]) + varvara(690, 760, 1.5, 1, sit=True, tilt=6, dress="#6a2e50", arm=[(-30, 80), (-60, 120)])
    b += gedeon(1000, 780, 1.5, -1, sit=True, tilt=-4, arm=[(-30, 70), (-40, 110)]) + marya(1290, 770, 1.5, -1, sit=True, arm=[(-30, 80), (-60, 120)])
    b += table(800, 650, 1000, 250, "#ece6d6") + plate(420, 668, "#b8602c", 1.0) + plate(620, 676, "#b8602c", 1.0) + plate(1000, 672, "#8aa050", 1.0) + plate(1200, 668, "#b8602c", 1.0) + lamp(800, 650, 1.1, "#e0a04a")
    return b


def marfa_kneels_liza():
    b = wall("#6a5a48", "#5a4a38", "#2e2018", 700) + glow(900, 380, 700, "#ffc873", .25) + icon_corner(1180, 170, 1.7) + bed(330, 740, 1.2)
    b += armchair(1000, 800, 1.3, "#5a4a30") + cat_asleep(990, 700, 1.3)
    b += liza(760, 840, 1.7, -1, sit=True, seat="#4a2e1c", tilt=6, arm=[(-10, 70), (-40, 70)], arm2=[(0, 60), (-20, 90)])
    b += squash(marfa(0, 0, 1.6, 1, tilt=10, arm=[(60, 60), (120, 70)], arm2=[(40, 80), (110, 95)]), 480, 860, 1.0, .72)
    b += door(1400, 860, 120, 540, "#3a2616") + nastasya(1460, 880, 1.2, -1, arm=[(-10, 30), (-30, 10)])
    return b


# ---------------------------------------------------------------- XL
def panshin_enters():
    b = room_night(41, 560) + cardtable(1000, 650, 460) + lamp(1000, 640, .9, "#e0a04a") + door(100, 650, 190, 470, "#2a1c14")
    b += marya(780, 850, 1.55, 1, sit=True, seat="#6a3a44", tilt=-6, arm=[(60, 50), (60, 110)], arm2=[(40, 70), (60, 120)]) + varvara(1260, 860, 1.55, -1, sit=True, seat="#4a2e1c", dress="#6a2e50", arm=[(-30, 70), (-60, 110)])
    b += panshin(260, 890, 1.7, 1, coat="#14141c", arm=[(10, 60), (20, 100)], arm2=[(-5, 70), (0, 110)])
    return b


def duet_at_piano():
    b = room_night(42, 1180) + g(piano(0, 0, 1.0), 1050, 780, 1.6) + stool(800, 780, 1.4)
    b += varvara(820, 790, 1.7, -1, sit=True, dress="#6a2e50", arm=[(-40, 20), (-70, -40)], arm2=[(-20, 70), (-30, 110)])
    b += panshin(430, 900, 1.8, 1, coat="#14141c", tilt=-6, arm=[(30, 20), (50, 40)], arm2=[(30, 60), (60, 90)])
    b += armchair(250, 900, 1.3, "#6a3a44") + marya(250, 880, 1.2, 1, sit=True, arm=[(30, 40), (50, 10)], arm2=[(20, 40), (40, 10)], tilt=4)
    b += lamp(1130, 462, .7, "#e0a04a")
    return b


def salon_chatter():
    b = room_night(43, 1240) + sofa(780, 850, 660, "#5a2e34")
    b += varvara(850, 830, 1.9, 1, sit=True, dress="#6a2e50", tilt=3, arm=[(50, 70), (110, 80)], arm2=[(10, 70), (30, 110)]) + panshin(620, 820, 1.9, 1, sit=True, coat="#14141c", tilt=-4, arm=[(-10, 70), (30, 100)])
    b += marya(180, 900, 1.5, 1, dress="#c48a9a", arm=[(20, 50), (60, 20)]) + gedeon(1450, 900, 1.5, -1, sit=False, tilt=0, arm=[(-20, 40), (-30, 0)])
    b += table(1230, 660, 220, 170, "#7a5a3a") + lamp(1230, 648, .8, "#e0a04a")
    return b


def liza_returns_cold():
    b = room_night(44, 700) + door(1260, 660, 210, 500, "#e8c878")
    b += glow(1360, 420, 380, "#ffe4a0", .35)
    b += liza(1320, 900, 1.9, -1, dress="#8c8aa0", arm=[(-10, 70), (-20, 110)], arm2=[(-5, 70), (0, 110)])
    b += varvara(520, 880, 1.7, 1, dress="#6a2e50", tilt=-3, arm=[(40, 60), (90, 90)]) + panshin(250, 880, 1.7, 1, coat="#14141c", arm=[(10, 60), (20, 100)])
    b += lamp(880, 700, .8, "#e0a04a")
    return b


def stool_at_feet():
    b = room_night(45, 1230) + armchair(1020, 850, 2.0, "#6a3a44", -1)
    b += marya(1020, 840, 1.75, -1, sit=True, tilt=-4, arm=[(-20, 70), (-60, 90)], arm2=[(-10, 60), (-30, 100)])
    b += stool(640, 880, 2.4) + varvara(640, 872, 1.55, 1, sit=True, dress="#6a2e50", tilt=8, arm=[(30, 80), (80, 120)], arm2=[(20, 90), (70, 125)])
    b += panshin(220, 680, 1.15, 1, coat="#14141c", arm=[(10, 60), (20, 100)]) + liza(370, 680, 1.1, -1, arm=[(-5, 70), (0, 110)])
    return b


def panshin_understand_you():
    b = room_night(46, 120) + glow(500, 420, 520, "#ffc873", .3) + lamp(1250, 700, .9, "#e0a04a") + table(1250, 700, 300, 150, "#7a5a3a")
    b += liza(900, 900, 2.2, -1, dress="#8c8aa0", tilt=-4, arm=[(-10, 70), (-40, 90)], arm2=[(-5, 70), (0, 110)])
    b += panshin(430, 900, 2.2, 1, coat="#14141c", tilt=5, arm=[(40, 60), (90, 40)], arm2=[(5, 70), (10, 110)])
    return b


def carriage_night():
    b = starsky(47, 90, 560) + moon(1400, 130, 44) + hill(520, "#161a2a", 47, 14) + rect(0, 560, W, 340, "#1c1a22") + rect(0, 760, W, 140, "#26222a")
    b += line(1480, 760, 1480, 330, "#2a2a30", 12) + rect(1450, 290, 60, 60, "#ffd88a", 6) + glow(1480, 320, 420, "#ffc873", .5)
    b += rect(190, 190, 1080, 480, "#241c28", 36) + rect(240, 240, 980, 330, "#3a2e44", 20) + rect(140, 150, 1180, 60, "#17121a", 20)
    b += vgrad(260, 262, 940, 290, "#5a4a40", "#3a2e34") + glow(1180, 400, 360, "#ffc873", .35)
    b += varvara(480, 640, 1.7, 1, dress="#6a2e50", sit=True, tilt=-6, arm=[(40, 70), (60, 120)])
    b += gedeon(1000, 640, 1.7, -1, sit=True, tilt=4, arm=[(-30, 60), (-40, 110)])
    b += ell(675, 616, 40, 14, "#2a1a24") + ell(718, 618, 30, 12, "#17121a")
    b += rect(190, 560, 1080, 20, "#17121a") + carriage_wheel(380, 720, 110, "#7a5a34") + carriage_wheel(1060, 720, 110, "#7a5a34")
    return b


def marfa_vigil():
    b = wall("#4a3e38", "#3e3430", "#241812", 700) + glow(1250, 300, 520, "#ffb050", .35) + icon_corner(1210, 130, 1.6, .7)
    b += bed(600, 760, 1.9, "#4a2c3a") + path("M340 470 C350 420 440 420 458 476 L458 496 L340 496 Z", "#2e1c12") + ell(402, 480, 40, 34, SKIN) + circ(414, 474, 5, INK) + circ(436, 476, 5, INK) + path("M416 500 q10 4 20 0", "none", "#9a5a4a", 3)
    b += path("M330 520 C400 500 520 520 700 540 L700 560 L330 560 Z", "#e6dfcf", e=op(.0))
    b += marfa(1000, 880, 1.8, -1, sit=True, seat="#4a2e1c", tilt=2, arm=[(-20, 80), (-60, 110)], arm2=[(-10, 90), (-30, 120)])
    return b


# ---------------------------------------------------------------- XLI
def lavretsky_vasilyevskoye():
    b = sky("dusk") + clouds(48, 5) + hill(470, "#7a8a5a", 48, 20) + ryefield(500, 49, col=("#c8a848", "#8a7228"))
    b += manor(300, 540, .7, False) + path("M300 560 C500 600 600 700 520 900 L1200 900 C1000 760 800 640 600 590 Z", "#cdb98c", e=op(.9)) + tree(1480, 640, 560, seed=50) + tree(120, 700, 420, seed=51)
    b += lavretsky(1000, 870, 1.55, -1, tilt=8, coat="#44503f", arm=[(-10, 70), (-30, 60)], arm2=[(10, 70), (10, 110)])
    b += dust(52, 880, 5, "#c8b078", 600, 1200)
    return b


def lavretsky_tarantass():
    b = sky("noon") + clouds(53, 4) + hill(470, "#7a8a5a", 53, 20) + ryefield(520, 54, col=("#d8b24a", "#b88c30"), waves=False) + rect(0, 700, W, 200, "#cdb98c")
    b += manor(220, 600, .55, False) + rect(100, 596, 40, 40, "#8a6a3a") + peasantwoman(168, 640, .5, 1, dress="#3a3236")
    b += dust(55, 800, 12, "#d8c8a0", 0, 900)
    b += horse(1060, 800, 1.1, 1, "#6a3c24") + horse(1330, 780, 1.0, 1, "#3a2a22")
    b += tarantass(680, 820, 1.4, 1) + lavretsky(660, 700, 1.1, 1, sit=True, arm=[(40, 70), (70, 70)], arm2=[(10, 80), (30, 100)])
    b += rect(540, 640, 220, 30, "#2a2218", e=op(0))
    return b


# ---------------------------------------------------------------- XLII
def lodgings_justine():
    b = wall("#8a7a62", "#7a6a52", "#3a2a1c", 660) + window(1150, 120, 280, 340, ("#aebcc8", "#dce0dc"), rain=False, seed=56, curtain="#5a4a3a") + frame(200, 160, 200, 150, "#4a4a5a") + rug(800, 840, 640, "#4a3a3a")
    b += sofa(450, 760, 380, "#4a3a2a")
    r = R(57)
    for i in range(8):
        b += rect(600 + r.uniform(-60, 460), 800 + r.uniform(0, 70), r.uniform(24, 50), r.uniform(18, 36), r.choice(["#8a2a2a", "#2a5a8a", "#c8a030"]), 3, f'transform="rotate({r.uniform(-40,40):.0f} 800 850)"')
    b += kid(1000, 780, .6, 1, col="#4a6a9a") + circ(930, 760, 14, "#8a2a2a")
    b += lavretsky(760, 890, 1.7, 1, arm=[(50, 40), (110, 10)], arm2=[(-5, 70), (0, 110)])
    b += justine(1250, 900, 1.8, -1, arm=[(-30, 70), (-60, 100)], arm2=[(-10, 70), (-30, 110)])
    ju = 1250
    b += path(f"M{ju-48} 724 L{ju+34} 724 L{ju+60} 890 L{ju-78} 890 Z", "#f4f1ea", e=op(.95)) + ell(ju - 70, 640, 26, 14, "#fff", op(.9)) + ell(ju + 40, 640, 26, 14, "#fff", op(.9))
    return b


def marfa_room(seed, lit=False):
    b = wall("#8a7658", "#7a6648", "#3a2616", 690) + glow(700, 380, 700, "#ffd890", .25)
    b += icon_corner(1220, 150, 1.5, .5) + rect(80, 330, 420, 330, "#5a3a22") + rect(100, 350, 380, 120, "#4a2e1c", 4) + rect(100, 490, 380, 140, "#4a2e1c", 4) + circ(290, 410, 8, GOLD) + circ(290, 550, 8, GOLD)
    b += window(640, 130, 220, 280, ("#e8a870", "#f6d890"), rain=False, seed=seed, curtain="#8a6a4a", garden=True)
    return b


def marfa_room_fuss():
    b = marfa_room(58)
    b += rug(760, 850, 560, "#6a3a30") + chair(1100, 860, 1.5, "#4a2e1c") + lavretsky(1070, 860, 1.8, -1, sit=True, tilt=5, arm=[(-20, 70), (-50, 90)], arm2=[(-10, 70), (-20, 100)])
    b += marfa(430, 870, 1.8, 1, hair="#e6e2dc", style="bun", tilt=-4, arm=[(50, 70), (100, 110)], arm2=[(60, 50), (110, 80)])
    b += rect(280, 660, 14, 40, "#ffffff", e=op(0)) + ada(790, 880, 1.7, -1, arm=[(-5, 60), (0, 100)])
    return b


def marfa_tells_news():
    b = marfa_room(59) + rug(800, 850, 640, "#6a3a30")
    b += table(560, 640, 320, 180, "#7a5a3a") + samovar(480, 640, .7)
    b += chair(300, 880, 1.6, "#4a2e1c") + marfa(330, 880, 1.8, 1, hair="#e6e2dc", sit=True, style="bun", arm=[(60, 60), (120, 40)], arm2=[(40, 80), (110, 70)])
    b += chair(1080, 890, 1.6, "#4a2e1c", -1) + lavretsky(1070, 890, 1.85, -1, sit=True, arm=[(-30, 80), (-60, 100)], arm2=[(-10, 70), (-30, 110)])
    return b


def liza_lavretsky_parting():
    b = marfa_room(60) + glow(1150, 300, 600, "#ffb868", .35) + rug(800, 860, 560, "#6a3a30") + door(120, 700, 210, 520, "#2a1a10")
    b += liza(260, 900, 1.9, 1, dress="#8c8aa0", tilt=-3, arm=[(-5, 70), (0, 110)], arm2=[(-5, 70), (0, 110)])
    b += lavretsky(900, 900, 2.0, -1, tilt=-3, arm=[(-30, 70), (-50, 100)], arm2=[(-5, 70), (0, 110)])
    return b


def liza_hands_face():
    b = marfa_room(61) + rug(800, 860, 640, "#6a3a30") + armchair(560, 900, 2.2, "#6a4a34", -1)
    b += liza(520, 880, 2.1, 1, dress="#8c8aa0", tilt=6, arm=[(30, 20), (30, -60)], arm2=[(25, 10), (28, -70)])
    b += lavretsky(1120, 900, 2.0, -1, arm=[(-20, 70), (-60, 90)], arm2=[(-5, 70), (0, 110)], tilt=-4)
    return b


def marfa_found_book():
    b = marfa_room(62) + rug(800, 860, 640, "#6a3a30") + door(1280, 700, 180, 480, "#2a1a10")
    b += chair(300, 880, 1.7, "#4a2e1c") + lavretsky(300, 880, 1.8, 1, sit=True, arm=[(30, 70), (60, 90)], arm2=[(5, 70), (10, 110)])
    b += liza(1100, 900, 1.8, -1, dress="#8c8aa0", arm=[(-5, 70), (0, 110)], arm2=[(-5, 70), (0, 110)])
    b += marfa(700, 900, 1.8, 1, hair="#e6e2dc", style="bun", arm=[(40, 20), (60, -60)], arm2=[(5, 70), (10, 110)])
    b += rect(740, 410, 44, 54, "#7a2a2a", 3, 'transform="rotate(-10 760 440)"') + rect(748, 418, 28, 6, GOLD)
    return b


def handkerchief_pic():
    b = marfa_room(63) + glow(1000, 400, 560, "#ffb868", .3) + rug(800, 860, 640, "#6a3a30") + door(1340, 700, 160, 480, "#2a1a10")
    b += chair(520, 880, 1.7, "#4a2e1c") + liza(500, 870, 1.9, 1, sit=True, dress="#8c8aa0", tilt=-3, arm=[(40, 30), (60, -20)], arm2=[(30, 70), (60, 100)])
    b += lavretsky(900, 900, 2.0, -1, tilt=14, arm=[(-50, 100), (-110, 190)], arm2=[(-5, 80), (0, 120)])
    b += handkerchief(600, 770, 1.3, 12) + marfa(1440, 900, 1.3, -1, hair="#e6e2dc", style="bun", arm=[(-5, 70), (0, 110)])
    return b


def marfa_honest_word():
    b = marfa_room(64) + glow(1100, 320, 500, "#ffb868", .3) + rug(800, 860, 640, "#6a3a30")
    b += armchair(1190, 900, 2.0, "#6a4a34", -1) + marfa(1190, 880, 1.9, -1, hair="#e6e2dc", style="bun", sit=True, arm=[(-50, 20), (-70, -40)], arm2=[(-10, 80), (-30, 120)])
    b += lavretsky(620, 900, 2.0, 1, tilt=8, arm=[(20, 70), (30, 100)], arm2=[(-5, 70), (0, 110)])
    return b


def back_steps():
    b = sky("dusk") + clouds(65, 3, 60, 200, "#f6d8b0") + hill(560, "#3a4a3a", 65, 14) + grass(600, ("#4a5a38", "#243a20"), 65, 40) + path("M700 640 C700 700 900 780 1500 860 L1500 900 L400 900 C400 800 560 700 700 640 Z", "#8a7a5a", e=op(.8))
    b += g(rect(-230, -330, 460, 330, "#d8c8a0") + rect(-230, -340, 460, 24, "#6a4a3a") + rect(-100, -240, 70, 90, "#ffc873") + rect(80, -240, 70, 90, "#ffc873") + rect(-30, -120, 90, 120, "#4a3024"), 300, 700, 1.1)
    b += glow(300, 520, 300, "#ffc873", .3) + "".join(rect(280 + 40 * i, 700 + 10 * i, 160 - 40 * i, 14, "#9a8a6a") for i in range(3))
    b += rect(1180, 500, 24, 260, "#6a5a40") + rect(1420, 500, 24, 260, "#6a5a40") + rect(1170, 490, 44, 20, "#8a7a5a") + rect(1410, 490, 44, 20, "#8a7a5a") + path("M1204 700 L1420 700", "none", "#4a3a2a", 10)
    b += lavretsky(960, 880, 2.0, 1, tilt=4, arm=[(10, 70), (20, 110)], arm2=[(-10, 70), (-10, 110)]) + footman(560, 840, 1.6, 1, tilt=6, arm=[(40, 50), (80, 80)], arm2=[(-20, 60), (-30, 100)])
    return b


PICS = {
    "08_drawing_room_arrival": drawing_room_arrival, "08_varvara_asks_pardon": varvara_asks_pardon, "08_mantilla_chat": mantilla_chat, "08_gedeonovsky_gossip": gedeonovsky_gossip,
    "08_liza_meets_varvara": liza_meets_varvara, "08_gloves_off": gloves_off, "08_varvara_at_piano": varvara_at_piano, "08_dinner_stone_marfa": dinner_stone_marfa,
    "08_marfa_kneels_liza": marfa_kneels_liza, "08_panshin_enters": panshin_enters, "08_duet_at_piano": duet_at_piano, "08_salon_chatter": salon_chatter,
    "08_liza_returns_cold": liza_returns_cold, "08_stool_at_feet": stool_at_feet, "08_panshin_understand_you": panshin_understand_you, "08_carriage_night": carriage_night,
    "08_marfa_vigil": marfa_vigil, "08_lavretsky_vasilyevskoye": lavretsky_vasilyevskoye, "08_lavretsky_tarantass": lavretsky_tarantass, "08_lodgings_justine": lodgings_justine,
    "08_marfa_room_fuss": marfa_room_fuss, "08_marfa_tells_news": marfa_tells_news, "08_liza_lavretsky_parting": liza_lavretsky_parting, "08_liza_hands_face": liza_hands_face,
    "08_marfa_found_book": marfa_found_book, "08_handkerchief": handkerchief_pic, "08_marfa_honest_word": marfa_honest_word, "08_back_steps": back_steps,
}

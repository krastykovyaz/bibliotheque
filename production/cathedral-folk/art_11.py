#!/usr/bin/env python3
"""Cathedral Folk, block 11 (IV.4 - V.1): the name-day ball, the postmistress's night, the death of Natalya Nikolaevna: the illustrations."""
import json
from leskov_common import *
try:
    import art_11h as HK
except ImportError:
    HK = None

CIRCLE = ("#2a3a2a", "#3a4a32")


# ---------------------------------------------------------------- helpers
def b11_rot(fig, x, y, deg):
    return f'<g transform="rotate({deg} {x} {y})">{fig}</g>'


def b11_morda(x, y, s=1.0, flip=1, sit=False, **k):
    """Mordokonaki: the large, white, stately Petersburg lady."""
    return woman(x, y, s * 1.06, flip, **{**dict(dress="#ece6ee", hair="#2a1c1a", style="bun", wide=1.45, sit=sit, collar="#c8a85a"), **k})


def b11_major(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .98, flip, **{**dict(coat="#4a4a38", hair="#9a9a92", style="short", moust="#9a9a92", wide=1.0), **k})


def b11_head_town(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.02, flip, **{**dict(coat="#3a2c30", hair="#7a7468", style="short", beard=("#7a7468", 30), wide=1.35, chain=True), **k})


def b11_postmaster(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .86, flip, **{**dict(coat="#5a4a3a", hair="#8a6a4a", style="bald", wide=.9), **k})


def b11_mouth(x, y, s=1.0, flip=1):
    S = s * 1.18
    return ell(x + 20 * S * flip, y - 300 * S, 10 * S, 13 * S, "#4a0c16")


def b11_flame(x, y, s=1.0):
    return glow(x, y - 30 * s, 120 * s, "#ff9a3a", .6) + g(path("M0 0 C-30 -30 -14 -60 0 -96 C18 -62 32 -34 0 0 Z", "#ff8a2a") + path("M0 -4 C-14 -22 -6 -40 0 -58 C8 -40 16 -22 0 -4 Z", "#ffd860"), x, y, s)


def b11_bottle(x, y, col="#2a4a30", s=1.0):
    return g(path("M-12 0 L-12 -70 C-12 -88 -5 -92 -5 -112 L5 -112 C5 -92 12 -88 12 -70 L12 0 Z", col) + rect(-6, -118, 12, 10, "#c8a85a") + rect(-12, -50, 24, 24, "#e8dcc0"), x, y, s)


def b11_glass(x, y, s=1.0, wine="#c8a040"):
    return g(path("M-14 -40 L14 -40 L8 -14 L-8 -14 Z", "#e8f0f4", e=op(.8)) + path("M-12 -40 L12 -40 L10 -30 L-10 -30 Z", wine) + rect(-2, -14, 4, 14, "#e8f0f4") + ell(0, 0, 10, 3, "#e8f0f4"), x, y, s)


def b11_loaf(x, y, s=1.0):
    """a prosphora: a small round white loaf with a seal."""
    return g(ell(0, 0, 32, 14, "#e6d09a") + ell(0, -8, 30, 12, "#f0dcaa") + circ(0, -8, 9, "none", 'stroke="#b8924a" stroke-width="3"') + line(0, -15, 0, -1, "#b8924a", 3) + line(-7, -8, 7, -8, "#b8924a", 3), x, y, s)


def b11_supper_table(y=650, x0=40, x1=1560, cloth="#efe9d8", n=9, seed=3, candles=(520, 1080)):
    b = vgrad(0, y + 150, W, H - y - 150, "#3a251c", "#180e0e") + rect(x0, y, x1 - x0, 150, "#d2cab4") + rect(x0, y, x1 - x0, 34, cloth) + rect(x0, y + 34, x1 - x0, 12, "#00000022")
    b += "".join(path(f"M{x} {y+148} q40 34 80 0 Z", "#d2cab4") for x in range(x0, x1, 80))
    b += "".join(line(x, y + 46, x + 30, y + 150, "#00000018", 5) for x in range(x0 + 60, x1, 160))
    r = R(seed)
    for i in range(n):
        x = x0 + 70 + i * (x1 - x0 - 140) / (n - 1)
        b += plate(x + r.uniform(-20, 20), y + 22, r.choice(["#b8602c", "#c89048", "#8a9a4a", "#a8483a"]), .62)
    for x in (320, 760, 1240):
        b += b11_bottle(x + r.uniform(-30, 30), y + 20, r.choice(["#2a4a30", "#4a2a2a", "#3a3a5a"]), .85)
    for x in (340, 900, 1400):
        b += b11_glass(x, y + 26, .9) + b11_glass(x + 64, y + 20, .9, "#a83a3a")
    for x in candles:
        b += candle(x, y + 22, 1.0)
    return b


def b11_ball_room(night=True, lit=True):
    return wallroom("#9a8a68", "#8a7a5a", lit=lit, night=night, seed=7, rugcol="#5a2a2c", wx=1180, curtain="#7a3038")


def b11_tent(night=True):
    b = vgrad(0, 0, W, H, "#7a6a4a", "#4a3e2a") + path("M800 -40 L-20 520 L-20 H L1620 H L1620 520 Z".replace("H", str(H)), "#a89a70", e=op(.35))
    b += path("M800 -40 L-20 520 L-20 20 Z", "#86784e") + path("M800 -40 L1620 520 L1620 20 Z", "#7a6c44")
    b += "".join(line(800, -40, x, H, "#5a4e30", 3, op(.5)) for x in range(-200, 1800, 220))
    b += rect(0, 640, W, H - 640, "#3a2e1e") + path("M0 640 L1600 640", "none", "#2a2014", 8)
    b += path("M1180 560 L1400 560 L1500 900 L1080 900 Z", "#10162a") + circ(1290, 650, 5, "#ffd890") + circ(1330, 700, 4, "#ffd890") + glow(1290, 780, 140, "#ff8a3a", .5) + b11_flame(1280, 790, .9)
    return b


def b11_street_slush(sky_kind="grey", seed=5):
    b = sky(sky_kind) + hill(420, "#6a6a62", seed, 18)
    for x, y, w, h in ((60, 470, 260, 150), (1260, 460, 300, 160), (470, 480, 200, 130)):
        b += rect(x, y, w, h, "#8a7a62") + path(f"M{x-20} {y} L{x+w/2} {y-60} L{x+w+20} {y} Z", "#5a4a3a") + rect(x + 30, y + 40, 40, 44, "#34303a") + rect(x + w - 80, y + 40, 40, 44, "#34303a")
    b += vgrad(0, 600, W, H - 600, "#6e6050", "#3e3428") + "".join(ell(200 + i * 240, 680 + (i * 53) % 160, 120, 18, "#8a9098", op(.5)) for i in range(7))
    b += "".join(path(f"M{x} 900 q60 -40 120 -60", "none", "#2a2018", 14, op(.35)) for x in (-40, 520, 1000))
    return b


# ---------------------------------------------------------------- the scenes
def morning_snack():
    b = wallroom("#b0a47c", "#a09468", lit=False, night=False, seed=9, rugcol="#6a2a2c", wx=1190, curtain="#7a3038") + sky("day").replace("", "") * 0
    b += g(table(0, 0, 420, 150, "#e8e0cc"), 1020, 690, 1.0) + samovar(1060, 684, .9) + cup(930, 686, 1.0) + cup(1160, 690, 1.0) + b11_loaf(990, 690, 1.0)
    b += sofa(300, 790, 420, "#6a3a3c")
    b += bizyukina(610, 790, 1.0, 1, arm=[(40, 50), (84, 30)]) + akhilla(250, 800, 1.0, 1, arm=[(46, 36), (92, 24)])
    b += b11_loaf(370, 520, .9)
    b += zakhary(1260, 800, 1.0, -1, arm=[(30, 50), (46, 28)]) + b11_loaf(1180, 660, .5) * 0 + cup(1226, 634, .8)
    b += pugovkin(880, 790, 1.0, 1, arm=[(40, 50), (70, 20)]) + poverdovnya(1430, 790, 1.0, -1, arm=[(30, 56), (46, 36)])
    b += paper_sheet(1360, 548, 52, 68, -10)
    return b


def pantry_exiles():
    b = rect(0, 0, W, H, "#2a2018") + rect(0, 0, W, 640, "#3a2c20") + vgrad(0, 640, W, 260, "#2a1c14", "#140e0a")
    for yy in (130, 300, 470):
        b += rect(60, yy, 600, 14, "#1a120c") + rect(940, yy, 600, 14, "#1a120c")
        for i in range(10):
            col = ["#2a4a30", "#4a2a2a", "#5a4a2a"][i % 3]
            b += b11_bottle(100 + i * 56, yy, col, .9) + b11_bottle(960 + i * 56, yy, col, .9)
    b += "".join(path(f"M{x} 0 L{x} 70", "none", "#2a1c14", 4) + ell(x, 100, 26, 44, "#a8584a") for x in (720, 800, 880))
    b += glow(800, 640, 700, "#ffc873", .4)
    bar = lambda x, y: g(rect(-60, -110, 120, 110, "#6a4a2a", 10) + rect(-60, -80, 120, 8, "#2a1c14") + rect(-60, -34, 120, 8, "#2a1c14") + ell(0, -110, 60, 12, "#7a5a36"), x, y, 1.0)
    b += bar(1010, 800) + candle(1010, 686, 1.15) + b11_glass(960, 690, 1.0) + b11_bottle(1070, 690, "#2a4a30", 1.0) + bar(120, 840) + bar(1500, 860)
    b += b11_major(420, 840, 1.0, 1, sit=True, seat="#5a3a22", arm=[(30, 56), (50, 36)]) + b11_head_town(1230, 850, 1.0, -1, sit=True, seat="#5a3a22", arm=[(30, 56), (46, 40)])
    b += akhilla(760, 830, 1.0, 1, arm=[(34, 30), (60, -14)]) + b11_glass(842, 520, 1.1, "#e8dcc0")
    return b


def sherry_table():
    b = b11_ball_room()
    b += g(table(0, 0, 360, 150, "#e8e0cc"), 1000, 720, 1.0) + b11_bottle(940, 716, "#e8e8f0", 1.0) + b11_bottle(1010, 716, "#7a3a2a", 1.0) + b11_glass(1080, 716, 1.0) + b11_glass(1120, 712, 1.0, "#c8a040")
    b += candle(1180, 716, .8)
    b += akhilla(540, 820, 1.0, 1, arm=[(50, 20), (100, -20)]) + b11_glass(660, 506, 1.2, "#d8d0a0")
    b += zakhary(790, 830, 1.0, -1, arm=[(30, 40), (76, 6)]) + poverdovnya(1280, 820, 1.0, -1, arm=[(20, 56), (30, 36)])
    b += bizyukina(250, 810, 1.0, 1) + pugovkin(1450, 830, 1.0, -1)
    return b


def b11_bg_supper(seed=7):
    b = b11_ball_room()
    b += frame(560, 120, 180, 150, "#5a4a60")
    return b


def poverdovnya_verses():
    b = b11_bg_supper()
    b += bizyukina(250, 700, 1.0, 1, sit=True) + b11_morda(520, 700, 1.0, 1, sit=True) + akhilla(1190, 700, 1.0, -1, sit=True) + varnava(1430, 700, 1.0, -1, sit=True)
    b += porokhontsev(1040, 700, 1.0, -1, sit=True) + b11_head_town(150, 700, 1.0, 1, sit=True)
    b += poverdovnya(800, 730, 1.0, 1, arm=[(40, 30), (74, -26)], arm2=[(-10, 40), (30, 22)]) + b11_supper_table(650) + paper_sheet(878, 394, 60, 80, 14)
    return b


def goblet_poem():
    b = b11_bg_supper()
    b += b11_morda(300, 700, 1.0, 1, sit=True) + pugovkin(1330, 700, 1.0, -1, sit=True) + poverdovnya(1130, 700, 1.0, -1, sit=True) + zakhary(120, 700, 1.0, 1, sit=True)
    b += porokhontsev(740, 820, 1.4, 1, arm=[(30, 20), (36, -70)]) + b11_supper_table(660, candles=(1000, 1250)) + b11_glass(760, 290, 1.5, "#a83a3a")
    return b


def many_years():
    b = b11_bg_supper()
    b += b11_rot(bizyukina(250, 700, 1.0, 1, sit=True), 250, 700, -8) + b11_rot(b11_morda(480, 700, 1.0, 1, sit=True), 480, 700, -10)
    b += b11_rot(pugovkin(1260, 700, 1.0, -1, sit=True), 1260, 700, 10) + b11_rot(poverdovnya(1450, 700, 1.0, -1, sit=True), 1450, 700, 12) + b11_rot(porokhontsev(1060, 700, 1.0, -1, sit=True), 1060, 700, 8)
    b += akhilla(780, 800, 1.1, 1, arm=[(46, 30), (70, -50)], arm2=[(-30, 20), (-40, -30)]) + b11_mouth(780, 800, 1.1) + b11_supper_table(660)
    b += "".join(path(f"M{830+i*70} {460-i*26} q{26+i*10} {18+i*8} {0} {70+i*36}", "none", "#f4e6b0", 6, op(.55 - i * .1)) for i in range(3))
    b += glow(760, 170, 260, "#ffc873", .3)
    return b


def choirmaster_boast():
    b = b11_bg_supper()
    b += zakhary(180, 720, 1.0, 1, sit=True, arm=[(30, 50), (50, 30)]) + pugovkin(480, 700, 1.0, 1, sit=True, arm=[(30, 50), (50, 20)]) + b11_morda(1250, 700, 1.0, -1, sit=True, arm=[(26, 40), (-10, 10)])
    b += b11_major(1480, 700, 1.0, -1, sit=True)
    b += akhilla(860, 790, 1.1, 1, arm=[(50, 36), (96, -20)], arm2=[(-24, 56), (-14, 100)]) + b11_supper_table(650, candles=(700, 1000))
    return b


def colonel_whisker():
    b = b11_tent()
    b += g(rect(-200, -10, 400, 20, "#4a3a22") + rect(-180, 10, 16, 120, "#4a3a22") + rect(164, 10, 16, 120, "#4a3a22"), 440, 680, 1.0)
    b += g(path("M-170 -120 L170 -120 L180 -20 L-180 -20 Z", "#4a4a40") * 0, 0, 0)
    b += paper_sheet(380, 672, 40, 54, 10) + paper_sheet(430, 676, 40, 54, -6) + candle(520, 670, 1.0) + b11_bottle(340, 674, "#2a4a30", .8)
    b += man(430, 770, 1.02, 1, sit=True, coat="#2c3e62", hair="#c0b8a8", style="short", moust="#d8d4c8", beard=("#d8d4c8", 24), wide=1.3, chain=True, arm=[(30, 50), (36, 22)])
    b += line(120, 150, 180, 260, "#c8a040", 6) + path("M100 190 L216 200", "none", "#e8d890", 10)
    for i, x in enumerate((720, 820, 920, 1020)):
        b += soldier(x, 840 - i * 6, 1.0 - i * .02, -1, arm=[(10, 70), (4, 118)], coat="#5a5e50")
    b += man(740, 840, 1.0, 1, coat="#3a4a62", hair="#4a2a1a", style="short", moust="#4a2a1a", wide=1.0, arm=[(40, 30), (84, 8)])
    return b


def chair_whisker():
    b = b11_ball_room()
    b += chair(800, 780, 1.1)
    b += poverdovnya(800, 770, 1.0, 1, sit=True, arm=[(26, 46), (44, 66)], arm2=[(-26, 46), (-4, 66)])
    b += varnava(1010, 820, 1.0, -1, arm=[(10, 40), (-42, 30)], arm2=[(0, 70), (4, 110)]) + akhilla(1300, 840, 1.0, -1, arm=[(0, 40), (-60, 0)])
    b += porokhontsev(380, 810, 1.0, 1, arm=[(10, 56), (20, 40)]) + zakhary(220, 820, 1.0, 1) + b11_head_town(560, 810, 1.0, 1) + b11_major(1500, 820, 1.0, -1)
    return b


def panic_lamp():
    b = b11_ball_room()
    b += path("M300 800 L620 800 L560 860 L260 860 Z", "#6a2a22", e=op(.7)) + b11_flame(430, 830, 1.3) + b11_flame(520, 836, 1.0)
    b += g(rect(-34, -80, 68, 28, "#c8603c", 6) + rect(-8, -52, 16, 40, "#b58a42"), 470, 830, 1.0, 1, 'transform-origin="470 830"')
    b += b11_rot(porokhontsev(1000, 840, 1.0, -1, arm=[(0, 40), (-30, 20)]), 1000, 840, 12)
    b += b11_rot(varnava(740, 830, 1.0, 1, arm=[(40, 20), (90, -10)], arm2=[(30, 30), (70, 20)]), 740, 830, -24)
    b += b11_rot(bizyukina(200, 800, 1.0, 1, arm=[(30, 20), (50, -40)], arm2=[(-20, 30), (-30, -30)]), 200, 800, -10) + b11_rot(b11_morda(1260, 800, 1.0, -1, arm=[(30, 40), (50, 10)]), 1260, 800, 6)
    b += b11_rot(akhilla(1450, 840, 1.0, -1, arm=[(30, 20), (40, -50)]), 1450, 840, 8) + b11_rot(pugovkin(1130, 820, 1.0, 1), 1130, 820, 10)
    b += poverdovnya(110, 400, .01, 1)
    return b


def dark_office():
    b = rect(0, 0, W, H, "#1a2230") + rect(0, 560, W, 340, "#10151e") + rect(160, 130, 190, 300, "#4a5668") + rect(1220, 130, 190, 300, "#4a5668") + line(255, 130, 255, 430, "#1a2230", 8) + line(1315, 130, 1315, 430, "#1a2230", 8)
    b += g(rect(-300, -20, 600, 24, "#241c18") + rect(-280, 4, 20, 150, "#241c18") + rect(260, 4, 20, 150, "#241c18"), 1000, 700, 1.0)
    b += path("M780 680 C820 620 1020 600 1200 680 L1200 700 L780 700 Z", "#2e3646") + ell(980, 650, 150, 36, "#364058")
    b += g(rect(-60, -140, 120, 140, "#2a2420", 4) + line(-60, -110, 60, -110, "#4a4036", 4) + ell(0, -80, 36, 34, "#4a4036"), 560, 660, 1.0)
    b += sofa(380, 800, 440, "#2a2a3a")
    b += b11_rot(varnava(380, 790, .8, 1, coat="#34364a", hair="#1a1210", trousers="#1a1a26"), 380, 790, 0) * 0
    b += f'<g transform="translate(300 690) rotate(-90) scale(.78)">' + varnava(0, 0, 1.0, 1, coat="#3a3c50", hair="#12100e", trousers="#22222e") + '</g>'
    b += woman(520, 830, 1.0, -1, dress="#1a1820", hair="#0a0808", style="short", wide=1.4, arm=[(10, -30), (-10, -90)], arm2=[(-10, 50), (0, 90)])
    b += glow(255, 280, 300, "#9ab0d0", .22)
    return b


def boots_dawn():
    b = vgrad(0, 0, W, 560, "#7a86a8", "#e8b498", "#f6d8a8") + circ(1240, 110, 40, "#e8e0d8", op(.5)) + hill(520, "#8a8a7a", 5, 16)
    b += "".join(rect(x, 470, 18, 150, "#5a4a3a") for x in range(0, W, 62)) + rect(0, 520, W, 12, "#4a3a2c") + rect(0, 570, W, 10, "#4a3a2c")
    b += house(1220, 520, 1.0, "#6a5a48", "#4a3a34") + rect(1110, 470, 32, 54, "#e8c870", e=op(.5))
    b += vgrad(0, 620, W, H - 620, "#6a5c48", "#3a3024") + ell(500, 800, 260, 26, "#7a8490", op(.45))
    b += varnava(600, 880, 1.05, 1, sit=True, coat="#5a5a62", arm=[(30, 80), (70, 120)], arm2=[(-10, 70), (50, 150)])
    b += rect(0, 840, W, 60, "#3a3024", e=op(.0)) + ell(640, 750, 10, 4, "#a8283a") + circ(612, 566, 4, "#b8283a") * 0
    b += g(ell(0, -8, 44, 14, "#3a2a22") + rect(-38, -26, 76, 18, "#2a1c16", 6), 330, 840, 1.0) + g(ell(0, 0, 90, 20, "#8a8a92") + ell(0, -16, 80, 22, "#6a6a72"), 1000, 850, 1.0)
    return b


def note_in_bed():
    b = wallroom("#a89aa8", "#988a98", lit=True, night=True, seed=3, rugcol="#4a2a44", wx=1210, curtain="#5a3a5a")
    b += glow(700, 560, 700, "#ffc873", .3)
    b += rect(220, 470, 40, 330, "#4a2e1c") + rect(240, 440, 560, 200, "#4a2e1c") + rect(240, 440, 540, 360, "#6a3e48", 14) * 0
    b += rect(300, 560, 640, 20, "#4a2e1c") + ell(420, 500, 70, 34, "#f4efe2")
    b += b11_morda(520, 770, 1.0, 1, sit=True, dress="#f2eef4", arm=[(30, 60), (70, 40)], arm2=[(-10, 40), (50, 20)], hair="#2a1c1a")
    b += rect(300, 660, 640, 150, "#6a3e5a", 16) + rect(300, 660, 640, 18, "#8a5e7a") + rect(300, 800, 640, 14, "#4a2e1c")
    b += paper_sheet(626, 520, 70, 96, -14)
    b += g(rect(-60, -20, 120, 20, "#4a2e1c", 6) + rect(-50, 0, 12, 100, "#4a2e1c") + rect(38, 0, 12, 100, "#4a2e1c") + path("M-50 -20 L50 -20 L40 -50 L-40 -50 Z", "#7a6a8a"), 1150, 740, 1.0)
    b += candle(1150, 692, 1.0) + path("M1118 590 L1150 560 L1182 590 Z", "#c0c0c8", e=op(.8)) * 0
    return b


def dying():
    b = wall("#b8a050", "#a89040", "#4a3220", 680) + window(1120, 120, 260, 330, ("#0e1230", "#2a2c58"), rain=False, seed=4, curtain=None, garden=False) + circ(1250, 220, 48, "#f4ecd0", op(.9))
    b += rect(100, 200, 60, 200, "#4a3220") + path("M120 190 L152 190 L136 150 Z", "#d8c8a0") + glow(700, 480, 560, "#ffc873", .28)
    b += rect(560, 400, 22, 400, "#4a2e1c") + rect(580, 450, 600, 260, "#4a2e1c") * 0
    b += natalya(760, 790, 1.0, 1, sit=True, arm=[(30, 60), (60, 30)], hair="#e8e4dc", dress="#d8d0dc")
    b += rect(560, 740, 700, 20, "#4a2e1c") + rect(580, 660, 680, 120, "#cdbca4", 14) + rect(580, 700, 680, 100, "#6a3a54", 12) + rect(580, 790, 680, 14, "#4a2e1c") + ell(660, 590, 60, 28, "#f4efe2") * 0
    b += chair(380, 800, 1.0, "#5a3a22") + tuberozov(350, 800, 1.0, 1, sit=True, arm=[(70, 80), (150, 66)], arm2=[(10, 80), (40, 110)])
    b += g(table(0, 0, 220, 110, "#7a5a3a"), 1440, 760, 1.0) + samovar(1440, 758, .75) + candle(1380, 760, .8) + books(1470, 758, 2)
    return b


def altar_dream():
    b = vgrad(0, 0, W, H, "#1a1a40", "#6a4a60", "#d8a860")
    b += glow(800, 180, 900, "#fff0b0", .65) + rect(0, 760, W, 140, "#3a2a40")
    for i, x in enumerate((60, 240, 1360, 1540)):
        b += rect(x - 40, 0, 80, 800, "#6a5a78", e=op(.8)) + rect(x - 52, 760, 104, 40, "#4a3a5a")
    for i, x in enumerate((400, 520, 1080, 1200)):
        b += rect(x - 22, 140, 44, 640, "#8a7a98", e=op(.7))
    b += "".join(line(800, 180, 800 + dx, 760, "#fff0c0", 3, op(.18)) for dx in range(-1200, 1300, 150))
    b += rect(560, 330, 480, 40, "#c8a850") + rect(580, 370, 440, 330, "#d8b860") + rect(620, 270, 360, 62, "#e8cc70") + rect(520, 700, 560, 26, "#b89840") + rect(480, 726, 640, 26, "#a88830")
    b += "".join(rect(640 + i * 34, 0, 4, 270, "#fff4c0", e=op(.35)) for i in range(10)) * 0
    b += glow(800, 330, 500, "#fff4b0", .7) + "".join(circ(x, 300 + (x * 7) % 40, 7, "#fff0b0") + glow(x, 300, 40, "#fff0b0", .6) for x in (440, 560, 680, 800, 920, 1040, 1160))
    b += f'<g transform="translate(720 880)">' + akhilla(0, 0, .86, 1, arm=[(30, 70), (86, 96)], arm2=[(30, 60), (80, 90)]) + '</g>'
    b += f'<g transform="translate(755 570) rotate(-84)">' + natalya(0, 0, .5, 1, sit=False, arm=[(0, 40), (0, 80)], arm2=[(0, 40), (0, 80)]) + '</g>'
    return b


def funeral():
    b = b11_street_slush("grey")
    b += "".join(tree(x, 640, 330, seed=x, leaf=("#4a4038", "#5a4c40", "#3a322c")) for x in (30, 1560)) * 0
    row = lambda fn, x, y, s, **k: fn(x, y, s, 1, **k)
    cx, cy = 780, 740
    b += akhilla(360, 740, .82, 1, coat="#1e1c22", arm=[(30, 40), (34, -80)]) + rect(374, 272, 8, 130, "#c8a040") * 0
    b += line(430, 300, 430, 600, "#6a5236", 10) + line(398, 340, 462, 340, "#6a5236", 10)
    b += zakhary(500, 760, .9, 1, arm=[(30, 56), (50, 40)])
    b += peasant(700, 740, .85, 1, arm=[(20, 40), (40, 20)]) + townsman(920, 740, .9, 1, arm=[(20, 40), (40, 20)])
    b += path("M640 480 L1060 440 L1070 470 L650 512 Z", "#5a4430") + rect(650, 500, 410, 16, "#3a2a1c") * 0 + path("M650 512 L1070 470 L1070 500 L650 540 Z", "#3a2a1c")
    b += path("M760 400 L1000 380 L1000 400 L760 420 Z", "#8a7a5a") * 0
    b += peasant(800, 760, .85, 1, coat="#5a4a38", arm=[(20, 30), (40, 10)]) + townsman(1000, 770, .9, 1, coat="#3a3a40", arm=[(20, 30), (40, 10)])
    b += tuberozov(1210, 830, 1.0, 1, arm=[(10, 70), (12, 112)]) + dwarf(1380, 830, 1.0, 1) + townswoman(1480, 800, .85, 1, dress="#2a2a30", hair="#1a1210") + peasantwoman(150, 800, .85, 1, dress="#3a3a40")
    return b


def petition_tea():
    b = wall("#6e5c42", "#5e4c34", "#3a2818", 660) + rect(80, 120, 14, 0, "#000") + glow(800, 440, 700, "#ffc873", .3)
    b += rect(1150, 120, 260, 340, "#2a1c12") + rect(1166, 136, 228, 308, "#7a6a3a") + circ(1280, 260, 56, "#d8b868") + path("M1230 380 L1330 380 L1310 300 L1250 300 Z", "#a02a2a") + glow(1280, 480, 150, "#ffc873", .7) + b11_flame(1280, 520, .4)
    b += rect(500, 560, 600, 28, "#4a3420") + rect(530, 588, 22, 220, "#4a3420") + rect(1050, 588, 22, 220, "#4a3420")
    b += samovar(800, 560, 1.15) + cup(640, 560, 1.0) + cup(980, 562, 1.0) + candle(1060, 558, .8)
    b += "".join(path(f"M{790+d} 330 q-16 -40 8 -74 q16 -34 -4 -64", "none", "#f4f0e8", 9, op(.35)) for d in (-10, 24))
    b += chair(380, 820, 1.0) + g(rect(-30, -6, 60, 12, "#5a3a22") + rect(-26, 6, 8, 70, "#5a3a22") + rect(18, 6, 8, 70, "#5a3a22"), 1000, 760, 1.2)
    b += tuberozov(330, 840, 1.0, 1, arm=[(30, 24), (30, -6)], arm2=[(40, 60), (64, 14)])
    b += paper_sheet(425, 478, 34, 74, 12)
    b += dwarf(1120, 800, 1.15, -1, arm=[(30, 60), (30, 30)], sit=True)
    return b


# ---------------------------------------------------------------- the lists for the master
_PEOPLE = {
    "morning_snack": morning_snack, "pantry_exiles": pantry_exiles, "sherry_table": sherry_table, "poverdovnya_verses": poverdovnya_verses, "goblet_poem": goblet_poem,
    "many_years": many_years, "choirmaster_boast": choirmaster_boast, "colonel_whisker": colonel_whisker, "chair_whisker": chair_whisker, "panic_lamp": panic_lamp,
    "dark_office": dark_office, "boots_dawn": boots_dawn, "note_in_bed": note_in_bed, "dying": dying, "altar_dream": altar_dream, "funeral": funeral, "petition_tea": petition_tea,
}
_PLAN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "plan_11.json")))


def _fn(p):
    if p["people"]:
        return _PEOPLE[p["func"]]
    return getattr(HK, p["func"]) if HK is not None and hasattr(HK, p["func"]) else None


SCENES_11 = [(p["part"], p["paragraph"], p["name"], _fn(p)) for p in _PLAN if _fn(p) is not None]

PART_ART_11 = {"IV.4": "1101_morning_snack", "IV.5": "1103_pantry_exiles", "IV.6": "1104_ferry_hut", "IV.7": "1106_poverdovnya_verses", "IV.8": "1111_chair_whisker",
               "IV.9": "1113_kitchen_knife", "IV.10": "1114_dark_office", "IV.11": "1117_note_in_bed", "IV.12": "1118_dying", "V.1": "1121_funeral"}

FIGURES_11 = [
    {"part": "IV.4", "after": 14, "art": "1101_morning_snack", "caption": "The name-day morning: Akhilla's prosphora and Zakhary's tea.", "caption_ru": "Именинное утро: просфора Ахиллы и чай отца Захарии."},
    {"part": "IV.5", "after": 8, "art": "1103_pantry_exiles", "caption": "The exiles in the pantry philosophise by one candle.", "caption_ru": "Изгнанники в кладовой философствуют при одной свече."},
    {"part": "IV.7", "after": 14, "art": "1106_poverdovnya_verses", "caption": "Captain Poverdovnya reads his verses to the guest from Petersburg.", "caption_ru": "Капитан Повердовня читает стихи петербургской гостье."},
    {"part": "IV.7", "after": 44, "art": "1108_many_years", "caption": "Akhilla's Many Years makes the whole house tremble.", "caption_ru": "Ахиллино «Многая лета» сотрясает весь дом."},
    {"part": "IV.8", "after": 16, "art": "1111_chair_whisker", "caption": "The trial of courage: Varnava before the captain's whisker.", "caption_ru": "Испытание храбрости: Варнава перед усом капитана."},
    {"part": "IV.10", "after": 20, "art": "1115_boots_dawn", "caption": "Varnava puts on his boots in the dawn street.", "caption_ru": "Варнава обувается на рассветной улице."},
    {"part": "IV.12", "after": 6, "art": "1118_dying", "caption": "Natalya Nikolaevna in the exile's yellow little room.", "caption_ru": "Наталья Николаевна в жёлтенькой комнатке ссыльного."},
    {"part": "IV.12", "after": 10, "art": "1119_altar_dream", "caption": "Natalya's dream: the altar of the huge pillars.", "caption_ru": "Сон Натальи Николаевны: алтарь с огромными столпами."},
    {"part": "V.1", "after": 4, "art": "1121_funeral", "caption": "Natalya Nikolaevna's funeral in the slush.", "caption_ru": "Похороны Натальи Николаевны по слякоти."},
]

"""Block 8 of Hadji Murat: chapters XXIV (Kamenev brings the news to the fort) and XXV (the flight, the chase, the ravine, the thistle)."""
from hmlib import *

SC = "#00000030"


# ---------------------------------------------------------------- local helpers
def hut(x, y, w=210, h=110, lit=False, seed=1):
    """A whitewashed Cossack hut with a thatched roof; (x, y) = bottom left."""
    b = rect(x, y - h, w, h, "#e6e0cc") + path(f"M{x-16} {y-h+4} L{x+w*.2} {y-h-52} L{x+w*.8} {y-h-52} L{x+w+16} {y-h+4} Z", "#a8945c")
    b += path(f"M{x-10} {y-h+2} L{x+w+10} {y-h+2}", "none", "#7a6a40", 5)
    b += rect(x + w * .58, y - h * .72, 38, 46, "#ffc873" if lit else "#3a3a46") + line(x + w * .58 + 19, y - h * .72, x + w * .58 + 19, y - h * .72 + 46, "#e6e0cc", 3)
    b += rect(x + w * .14, y - h * .62, 34, h * .62, "#5a4030")
    return b + (glow(x + w * .58 + 19, y - h * .5, 120, "#ffc873", .45) if lit else "")


def bushes(x, y, w, h, seed=1, cols=("#3a5436", "#4a6640", "#2e4430"), n=16):
    r = R(seed)
    return "".join(ell(x + r.uniform(-w, w), y - r.uniform(0, h), r.uniform(.2, .4) * w, r.uniform(.25, .5) * h, r.choice(cols)) for _ in range(n))


def blossom_tree(x, base, h, seed=1):
    return tree(x, base, h, leaf=("#f4e4e6", "#efd2d8", "#e6f0d8"), seed=seed)


def dust(x, y, n=7, s=1.0, seed=1, col="#d8c8a8", o=.55):
    r = R(seed)
    return "".join(ell(x + r.uniform(-60, 60) * s, y - r.uniform(0, 70) * s, r.uniform(40, 80) * s, r.uniform(22, 44) * s, col, op(f"{o * r.uniform(.5, 1):.2f}")) for _ in range(n))


def shadow(x, y, rx=60, ry=9):
    return ell(x, y, rx, ry, "#00000040")


def thistle(x, y, s=1.0):
    """A crushed thistle: the stem kinked and bent over, the crimson flower head hanging to the earth, torn jagged leaves."""
    b = ""
    for lx, ly, d in ((-10, -40, -1), (8, -80, 1), (-6, -120, -1)):
        b += path(f"M{lx} {ly} l{d*30} -14 l{d*8} 14 l{d*26} -8 l{-d*2} 16 l{d*28} 2 l{-d*18} 14 l{d*16} 10 l{-d*30} 2 l{-d*40} 2 Z", "#5f7f40")
    b += path("M0 0 C4 -70 -6 -140 12 -196", "none", "#5a7a3a", 13) + path("M12 -196 C64 -214 124 -176 140 -108", "none", "#4a6a30", 12)
    b += circ(12, -196, 9, "#c9d6a0")
    hx, hy = 142, -92
    b += g("".join(path(f"M0 0 L{math.cos(a)*62:.0f} {math.sin(a)*62:.0f}", "none", c, 7) for a, c in ((1.2, "#b0307a"), (1.5, "#c0408c"), (1.8, "#a02870"), (2.1, "#c0408c"), (.9, "#9a2a6a"), (2.4, "#b0307a"), (1.35, "#d060a0"), (1.65, "#b0307a"), (1.95, "#c0408c"))), hx, hy)
    b += ell(hx, hy - 6, 34, 28, "#5a7a3a") + "".join(path(f"M{hx-30+k*10} {hy-14+(k%2)*10} l{(k%3)*3-3} -12", "none", "#3a5a28", 3) for k in range(7))
    b += path(f"M{hx+30} {hy+20} l30 18 M{hx-10} {hy+50} l-14 26", "none", "#c0408c", 5)
    return g(b, x, y, s)


# ---------------------------------------------------------------- XXIV
def b801():
    b = sky("dusk") + glow(1100, 560, 520, "#ffb070", .55) + mountains(600, ("#8a7a9c", "#6a6488", "#4c4a6c"), 4, True, 180)
    b += hill(650, "#4a5a3a", 2, 20) + forest(640, 6, 9, h0=170, x1=520) + fort(1290, 700, .62) + hill(730, "#3a4a30", 5, 24)
    b += ground(760, "#3a4a2e", "#222c1c") + tufts(3, 770, 880, 26, "#55683a")
    b += fire(330, 790, 1.3) + soldier(200, 800, 1.1, 1, sit=True, seat="#5a4630") + soldier(470, 800, 1.1, -1, sit=True, seat="#5a4630")
    b += shadow(820, 812, 110) + butler(820, 800, 1.55, 1, arm=[(34, 40), (76, 6)], arm2=[(-4, 60), (10, 108)])
    return b


def b802():
    b = sky("night") + stars(3, 70, 380) + mountains(520, ("#2c3a58", "#222e4a", "#1a2440"), 6, True, 150)
    b += ground(560, "#3a4a50", "#1e2a30") + path("M-40 900 C300 700 800 640 1700 600 L1700 700 C900 740 500 800 200 900 Z", "#9aa0a0", e=op(.55))
    for k, (hx, hy, hw) in enumerate(((1080, 600, 190), (1330, 580, 170), (60, 590, 160))):
        b += hut(hx, hy, hw, 96, lit=k == 0, seed=k)
    b += glow(250, 640, 240, "#ff9a3a", .45) + "".join(rider(250 + k * 90, 650, .22, 1, murid, "#2a2a2a") for k in (0, 1, 2))
    b += shadow(560, 810, 140, 12) + shadow(960, 810, 150, 12)
    b += marya(560, 800, 1.5, 1, arm=[(10, 56), (-4, 100)], arm2=[(-6, 60), (14, 100)]) + butler(940, 800, 1.5, -1, arm=[(18, 60), (26, 110)])
    b += mist(790, 40, .15, 5)
    return b


def b803():
    b = sky("night") + stars(5, 60, 360) + mountains(500, ("#2c3a58", "#222e4a", "#1a2440"), 8, True, 130)
    b += ground(540, "#3a4a50", "#1e2a30") + hut(930, 650, 330, 150, lit=True) + hut(1330, 640, 200, 120)
    b += path("M-40 900 C300 760 800 700 1700 700 L1700 790 C900 800 500 830 200 900 Z", "#9aa0a0", e=op(.5))
    b += horse(1260, 770, .8, -1, "#6a5a48") + horse(200, 760, .7, 1, "#4a3a30")
    b += shadow(720, 810, 130, 12) + shadow(1040, 810, 120, 12) + shadow(400, 810, 120, 12)
    b += marya(410, 800, 1.5, 1, arm=[(14, 56), (10, 98)]) + butler(250, 800, 1.45, 1)
    b += kamenev(740, 800, 1.5, 1, arm=[(34, 40), (82, 40)], arm2=[(-6, 60), (6, 110)])
    b += cossack(1030, 800, 1.45, -1, arm=[(16, 70), (20, 124)])
    b += ell(995, 740, 28, 36, "#8a7a5a") + path("M975 712 q20 -14 40 0", "none", "#5a4a30", 5)
    return b


def b804():
    b = sky("night") + stars(9, 60, 360) + mountains(480, ("#2c3a58", "#222e4a", "#1a2440"), 2, True, 120) + ground(560, "#34444a", "#1c262c")
    b += rect(760, 180, 840, 620, "#cfc8b0") + path("M730 190 L1630 190 L1630 150 L790 130 Z", "#6a4a3a") + rect(760, 720, 840, 80, "#9a9482")
    for wx in (860, 1130, 1400):
        b += rect(wx, 330, 180, 200, "#ffc873") + rect(wx + 86, 330, 8, 200, "#8a6a40") + rect(wx, 420, 180, 8, "#8a6a40") + glow(wx + 90, 430, 260, "#ffc873", .35)
    b += ell(930, 470, 22, 28, "#3a2a22") + ell(1180, 468, 22, 28, "#2e2a30") + ell(1215, 480, 22, 28, "#3a2a22") + ell(1470, 470, 22, 28, "#2e2a30")
    b += rect(920, 560, 18, 20, "#5a3a2a")
    b += rect(700, 760, 300, 40, "#8a8470") + rect(740, 720, 260, 40, "#9a9482")
    b += shadow(570, 812, 140, 12)
    b += marya(850, 722, 1.3, -1, sit=True, arm=[(8, 50), (-10, 80)], arm2=[(-6, 58), (-4, 88)]) + butler(520, 800, 1.5, 1, arm=[(20, 60), (28, 112)])
    b += moon_light()
    return b


def moon_light():
    return glow(300, 160, 260, "#e8e8f8", .25)


# ---------------------------------------------------------------- XXV
def b805():
    b = sky("day") + mountains(540, ("#7a90b0", "#667ca0", "#52698e"), 11, True, 190) + mist(560, 90, .3, 6)
    b += hill(600, "#7ea05a", 3, 22) + fort(260, 640, .5) + "".join(hut(760 + k * 150, 640 + (k % 2) * 20, 120, 70, seed=k) for k in range(4))
    b += blossom_tree(560, 700, 190, 2) + blossom_tree(1450, 720, 210, 5) + blossom_tree(1180, 680, 150, 7)
    b += ground(690, "#86a85e", "#4e6a3a") + path("M-40 780 C400 740 1000 730 1700 760 L1700 850 C1000 830 400 830 -40 860 Z", "#c0b090", e=op(.8)) + tufts(4, 700, 780, 20, "#5a7a3a")
    b += rider(1210, 800, .85, 1, cossack, "#8a4a26") + rider(940, 806, .95, 1, hadji, "#ece8e0") + rider(700, 804, .8, 1, eldar, "#3a2a22") + rider(520, 806, .8, 1, khanefi, "#4a3a2c") + rider(340, 808, .78, 1, cossack, "#5a4a3a")
    return b


def b806():
    b = sky("day") + mountains(520, ("#7a90b0", "#667ca0", "#52698e"), 12, True, 200)
    b += hill(580, "#86a85e", 4, 24) + ground(640, "#8aac5e", "#52703c") + tufts(8, 650, 880, 40, "#4e6a34")
    b += rider(1410, 560, .26, 1, murid, "#4a3a2c") + rider(1330, 580, .26, 1, murid, "#6a4a30")
    b += dust(430, 820, 9, 1.5, 3) + rider(190, 832, .55, 1, cossack, "#5a3a26") + rider(300, 836, .55, 1, cossack, "#6a4a30")
    b += dust(720, 830, 8, 1.2, 4) + rider(1020, 805, 1.05, 1, cossack, "#9a4a26", arm=[(40, 20), (88, 10)])
    b += dust(1150, 790, 7, 1.0, 5) + rider(1360, 780, .98, 1, hadji, "#ece8e0", arm=[(24, 46), (44, 66)], arm2=[(-4, 60), (8, 92)])
    return b


def b807():
    b = sky("day") + mountains(500, ("#7a90b0", "#667ca0", "#52698e"), 14, True, 180)
    b += hill(560, "#86a85e", 6, 22) + fort(250, 590, .55) + ground(600, "#8aac5e", "#52703c") + tufts(2, 620, 880, 36, "#4e6a34")
    b += dust(1250, 640, 11, 1.6, 7, "#d8c8a8", .6) + "".join(rider(1190 + k * 52, 650 + (k % 2) * 14, .2, 1 if k % 2 else -1, murid, "#3a3028") for k in range(5)) + horse(1400, 636, .3, -1, "#7a4a2a")
    b += dust(1000, 820, 8, 1.4, 9)
    b += rider(820, 808, 1.1, -1, cossack, "#6a4428", arm=[(30, 40), (62, 70)])
    b += dust(430, 650, 4, .6, 3, "#d8c8a8", .35)
    return b


def b808():
    b = sky("dusk") + glow(300, 540, 500, "#ffa070", .5) + mountains(520, ("#8a7a9c", "#6a6488", "#4c4a6c"), 15, True, 170) + hill(580, "#4a5a3a", 8, 20)
    b += ground(600, "#4a5a40", "#232e24")
    for k in range(5):
        b += path(f"M-40 {640+k*42} C400 {630+k*42} 1000 {650+k*42} 1700 {636+k*42} L1700 {660+k*42} C1000 {672+k*42} 400 {652+k*42} -40 {664+k*42} Z", "#e8a890", e=op(.5))
    b += bushes(1330, 660, 230, 110, 4, ("#2e4430", "#3a5436", "#243a2a"), 20) + tree(1180, 650, 150, "#2a1c14", ("#2e4430", "#243a2a"), 3)
    b += reeds()
    b += rider(1020, 798, .98, 1, hadji, "#ece8e0") + rider(760, 806, .85, 1, khanefi, "#3a2a22") + rider(560, 806, .8, 1, eldar, "#4a3a2c") + rider(380, 808, .78, 1, gamzalo, "#5a3a26") + rider(220, 810, .76, 1, bata, "#2a2420")
    return b


def reeds():
    r = R(5)
    return "".join(path(f"M{x:.0f} 880 q{r.uniform(-8, 8):.0f} -40 {r.uniform(-6, 6):.0f} -{r.uniform(60, 100):.0f}", "none", "#1e2a1c", 4) for x in [r.uniform(0, 1600) for _ in range(34)] if 780 < 880)


def b809():
    b = sky("night") + stars(2, 90, 430) + mountains(520, ("#2c3a58", "#222e4a", "#1a2440"), 3, True, 140) + ground(560, "#27342e", "#121a18")
    b += bushes(780, 640, 420, 200, 9, ("#1e3228", "#27402e", "#16261e"), 30) + ell(780, 480, 300, 22, "#aab8d0", op(.12))
    b += horse(200, 780, .72, 1, "#8a8478") + horse(380, 760, .66, -1, "#3a2a22")
    for k in (0, 1):
        b += ell(1150 + k * 130, 770 - k * 6, 70, 26, "#1a1210") + circ(1105 + k * 130, 760 - k * 6, 20, "#3a3028")
    b += ell(560, 744, 64, 50, "#3a342e") + shadow(560, 800, 120, 10)
    b += hadji(556, 790, 1.35, 1, sit=True, arm=[(16, 50), (50, 20)], arm2=[(-6, 60), (14, 96)], tilt=-10)
    b += glow(560, 440, 360, "#aab8e8", .12)
    return b


def b810():
    b = sky("dawn") + glow(520, 560, 520, "#ffd0a0", .5) + mountains(500, ("#8a84a8", "#6e6a92", "#54527a"), 17, True, 160) + hill(580, "#6a8050", 11, 18)
    b += ground(610, "#788e54", "#445a34") + tufts(6, 640, 880, 30, "#4e6a34") + mist(640, 70, .3, 3)
    b += bushes(1180, 690, 250, 130, 11, ("#2e4430", "#3a5436", "#243a2a"), 24) + smoke(1100, 620, 5, 2, "#e8e4dc", .6) + smoke(1250, 640, 6, 5, "#e8e4dc", .55) + smoke(1190, 600, 4, 7, "#e8e4dc", .5)
    for k, (rx, ry) in enumerate(((820, 650), (860, 720), (1000, 760), (1500, 680), (1520, 760), (1400, 600), (900, 600))):
        b += rider(rx, ry, .34, 1 if rx < 1180 else -1, murid, ["#4a3a2c", "#5a3a26", "#3a3028"][k % 3])
    b += shadow(480, 812, 160, 12) + rider(480, 806, 1.1, 1, murid, "#4a3028", coat="#5a4638", arm=[(40, 30), (80, 22)], hatcol="#6a6258")
    b += rider(180, 806, .95, 1, cossack, "#6a4a30")
    return b


def b811():
    b = sky("dawn") + glow(1400, 330, 520, "#ffe0a0", .55) + mountains(480, ("#8a84a8", "#6e6a92", "#54527a"), 5, True, 150)
    b += ground(560, "#6a7e4c", "#3a4e2c") + bushes(1000, 600, 420, 160, 3, ("#2e4430", "#3a5436"), 22) + bushes(300, 640, 260, 130, 5, ("#2e4430", "#3a5436"), 12)
    for k, (sx, sy, sc) in enumerate(((860, 650, .3), (980, 670, .34), (1120, 640, .3), (1240, 680, .36), (1380, 650, .32), (1050, 700, .38))):
        b += man(sx, sy + 120 * sc, sc * 1.25, -1, coat="#2a2a2a", trousers="#1e1c1c", hair="#1a1410", arm=[(30, 40), (50, 60)]) + g(papakha(1.0, "#2c2622"), sx, sy + 120 * sc, sc * 1.25, -1)
    b += smoke(1000, 600, 6, 1, "#e0dcd2", .6) + smoke(1200, 640, 6, 2, "#e0dcd2", .55) + smoke(880, 620, 5, 3, "#d8d4cc", .5) + ell(800, 600, 700, 60, "#e8e4da", op(.25))
    b += path("M-40 900 L-40 700 C200 660 520 650 760 700 L880 900 Z", "#4a3a2c") + path("M-40 700 C200 660 520 650 760 700", "none", "#6a5a46", 10)
    b += "".join(path(f"M{x} 700 l{(x%7)-3} -40", "none", "#3a5436", 5) for x in range(40, 760, 50))
    b += shadow(260, 800, 120, 10) + hadji(240, 796, 1.5, 1, arm=[(30, 36), (74, 10)], arm2=[(-4, 62), (10, 108)])
    b += shadow(520, 800, 90, 10) + eldar(520, 796, 1.45, 1, arm=[(40, -10), (60, -60)], arm2=[(-4, 62), (10, 108)])
    return b


def b812():
    b = sky("warm") + glow(1250, 300, 600, "#ffe8b0", .55) + mountains(440, ("#a8a8c0", "#8a8aac", "#6e6e96"), 7, True, 140) + hill(520, "#7a9058", 9, 14)
    b += bushes(500, 560, 400, 150, 13, ("#2e4430", "#3a5436", "#4a6640"), 24) + "".join(circ(300 + k * 55, 470 + (k % 3) * 26, 10, "#f4e8ee") for k in range(11))
    b += "".join(rider(1220 + k * 54, 560 + (k % 2) * 12, .22, -1, murid, "#4a3a2c") for k in range(3)) + smoke(480, 520, 4, 3, "#e8e4dc", .25)
    b += path("M-40 900 L-40 580 C300 560 800 550 1700 590 L1700 900 Z", "#5a4332") + "".join(path(f"M-40 {640+k*46} C400 {630+k*46} 1000 {650+k*46} 1700 {636+k*46}", "none", "#43301f", 14 + k * 3) for k in range(5))
    b += path("M300 640 C380 700 560 720 720 700", "none", "#9a9a9a", 10, op(.5))
    b += ell(700, 705, 60, 26, "#8a847c") + ell(700, 690, 56, 22, "#6a6560") + path("M650 700 Q700 712 750 698", "none", "#00000040", 3)
    b += path("M1080 640 C1240 740 1440 740 1600 660", "none", "#3a2a1e", 40, op(.55))
    b += thistle(1190, 790, 1.7)
    return b


def b813():
    b = sky("warm") + glow(1200, 300, 520, "#ffd890", .6) + mountains(560, ("#b8a8a0", "#9a8c98", "#7a7088"), 3, True, 190)
    b += aul(900, 760, 1.0, True, 3, 5) + hill(760, "#7a8a56", 5, 14)
    b += ground(780, "#7a8a56", "#4a5a36") + tufts(6, 790, 890, 24, "#5a6a3a")
    b += mountain_woman(440, 800, 1.5, 1, arm=[(20, 50), (40, 80)]) + boy(640, 800, 1.5, -1) + rider(1250, 790, .5, -1, hadji, "#ece8e0")
    return b


def b814():
    b = sky("day") + mountains(500, ("#7a90b0", "#667ca0", "#52698e"), 18, True, 170) + hill(600, "#86a85e", 2, 20)
    b += fort(850, 700, .95) + ground(700, "#86a85e", "#4e6a3a") + path("M-40 800 C400 760 1000 750 1700 780 L1700 860 C1000 840 400 840 -40 870 Z", "#c0b090", e=op(.8))
    b += blossom_tree(1450, 740, 200, 4) + officer(450, 800, 1.5, 1, hair="#9a9a96", moust="#9a9a96", arm=[(30, 40), (66, 30)])
    b += rider(960, 806, 1.0, 1, cossack, "#9a4a26") + rider(1180, 808, .85, 1, cossack, "#5a4a3a")
    return b


FUNCS = {"801_butler_camp_dusk": b801, "802_moon_walk": b802, "803_kamenev_arrives": b803, "804_porch_moon": b804,
         "805_ride_out_spring": b805, "806_chase_gallop": b806, "807_alarm_gallop": b807, "808_dusk_to_the_islet": b808,
         "809_thicket_night": b809, "810_dawn_ring": b810, "811_smoke_in_the_bushes": b811, "812_papakha_and_thistle": b812,
         "813_memory_aul": b813, "814_fort_gate": b814}

SCENES = [("XXIV", 1, "801_butler_camp_dusk"), ("XXIV", 5, "802_moon_walk"), ("XXIV", 27, "803_kamenev_arrives"), ("XXIV", 42, "804_porch_moon"),
          ("XXV", 1, "805_ride_out_spring"), ("XXV", 6, "806_chase_gallop"), ("XXV", 20, "807_alarm_gallop"), ("XXV", 26, "808_dusk_to_the_islet"),
          ("XXV", 29, "809_thicket_night"), ("XXV", 33, "810_dawn_ring"), ("XXV", 38, "811_smoke_in_the_bushes"), ("XXV", 42, "812_papakha_and_thistle")]

ALT = {
    "801_butler_camp_dusk": "At sunset Butler stands on a hillside above the fort pointing at the mountains, while two soldiers sit by a campfire.",
    "802_moon_walk": "Under a bright moon Marya Dmitrievna and Butler stand on a pale road between whitewashed huts, a distant revel glowing behind them.",
    "803_kamenev_arrives": "Officer Kamenev with a Cossack and horses halts by the lit house at night, talking with Marya Dmitrievna and Butler.",
    "804_porch_moon": "Marya Dmitrievna sits turned away on the porch step while Butler stands near; the lit windows show silhouettes of officers.",
    "805_ride_out_spring": "On a spring morning Hadji Murat on a white horse rides from the fort between blossoming trees with his men and Cossacks.",
    "806_chase_gallop": "Hadji Murat gallops across a green field on his white horse, a Cossack on a red horse racing after him through clouds of dust.",
    "807_alarm_gallop": "A lone Cossack gallops toward the fort while a dust cloud with tiny riders and a loose horse lies far behind him.",
    "808_dusk_to_the_islet": "At dusk Hadji Murat and his men ride tired horses across flooded rice fields toward a small island of bushes.",
    "809_thicket_night": "Night in the thicket: Hadji Murat sits on a stone under the stars listening, his men resting and horses grazing nearby.",
    "810_dawn_ring": "At dawn riders ring a thicket from which puffs of smoke rise, while a militia commander calls out to it.",
    "811_smoke_in_the_bushes": "Hadji Murat and Eldar stand behind an earthen bank in morning smoke while dark figures advance far off through bushes.",
    "812_papakha_and_thistle": "A grey papakha lies in the grass by a quiet thicket at dawn; in the foreground a thistle lies crushed in a ploughed field.",
    "813_memory_aul": "In golden light a mountain village on its slope, a mother with her son in the foreground, a rider far away.",
    "814_fort_gate": "Before the fort in spring a commander speaks with Cossacks about to ride out with Hadji Murat.",
}

PART_ART = {"XXIV": "802_moon_walk", "XXV": "812_papakha_and_thistle"}

FIGS = [("813_memory_aul", "Hadji Murat's last thoughts: the aul, his mother and his son.", "Последние мысли Хаджи-Мурата: аул, мать и сын."),
        ("814_fort_gate", "The commander of the fort lets Hadji Murat ride out with a Cossack escort.", "Начальник крепости отпускает Хаджи-Мурата на прогулку с конвоем казаков.")]

FX = {"804_porch_moon": "flicker"}

FOCUS = {"812_papakha_and_thistle": [[0.74, 0.82], [0.44, 0.78], [0.3, 0.6]], "806_chase_gallop": [[0.84, 0.82], [0.64, 0.82], [0.3, 0.8]]}

#!/usr/bin/env python3
"""Notes from the House of the Dead, block 1 (I.0-I.1): the illustrations with people (no-people ones are in art_1h)."""
from dead_common import *
try:
    import art_1h as HK
except ImportError:
    HK = None

FREE = dict(coat="#2b2a3a", trousers="#201d28", chained=False, shirt="#efe9dc")   # Goryanchikov in free clothes


def b1_dusk_sky(top="#2a3350", mid="#7a6a7a", bot="#e0a878", h=560):
    return vgrad(0, 0, W, h, top, mid, bot)


def b1_stars(seed, n=40):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, 300), r.uniform(1, 2.4), "#fff", op(f"{r.uniform(.4,.9):.2f}")) for _ in range(n))


def b1_barrack(night=True, seed=4):
    """long low barrack interior: wall, vault, two rows of plank beds receding, floor"""
    b = barrack_wall("#6e5f4c" if night else "#8a7a62", 640)
    b += rect(0, 0, W, H, "#10090a", 0, op(.35 if night else .1))
    b += "".join(rect(x, 560, 8, 80, "#00000030") for x in range(40, W, 160))
    b += plank_bed(380, 600, 700) + plank_bed(1180, 600, 700)
    b += rect(0, 640, W, 4, "#2a1c14")
    return b


def b1_smoke(seed, x0, x1, y0, y1, n=14):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(60, 160), r.uniform(20, 40), "#c9b99a", op(f"{r.uniform(.05,.14):.2f}")) for _ in range(n))


def b1_chair(x, y, s=1.0, col="#5a3e22"):
    return g(rect(-40, -90, 80, 14, col, 4) + rect(-36, -76, 10, 76, col) + rect(26, -76, 10, 76, col) + rect(-40, -200, 10, 114, col), x, y, s)


# ---------------------------------------------------------------- I.0
def gvozdikov_lessons():
    b = wall("#b8a47e", "#a8946c", "#4a3020", 640)
    b += window(1150, 120, 280, 300, sky=("#bcd0e0", "#e8e4d0"), rain=False, curtain="#7a3a42")
    b += rect(80, 130, 120, 160, GOLD, 4) + rect(90, 140, 100, 140, "#5a6a58")
    b += table(560, 520, 560, 200, "#e9e2d0")
    b += samovar(740, 515, .6)
    girls = [("#5a7aa8", "#e2b45c", "bun"), ("#a85a6a", "#7a4a2a", "short"), ("#6a9a78", "#c89048", "bun"), ("#c8a050", "#5a3a24", "short"), ("#8a6aa8", "#e2b45c", "bun")]
    for i, (d, h, st) in enumerate(girls):
        x = 640 + i * 110 if i < 2 else 560 + (i - 2) * 140
        b += woman(x, 800 if i < 2 else 880, .62 + .04 * (i % 2), -1, d, h, st, arm=[(10, 56), (-30, 70)], arm2=[(-4, 50), (-26, 80)]) if i < 2 else woman(x, 880, .78, 1, d, h, st, tilt=4)
    b += table(560, 520, 560, 200, "#e9e2d0")[0:0]
    b += rect(430, 500, 120, 14, "#8a2a2a", 2) + rect(440, 488, 100, 12, "#efe6d2", 2)
    b += goryanchikov(330, 830, 1.5, 1, arm=[(14, 60), (60, 70)], arm2=[(-4, 62), (30, 84)], **FREE)
    return b


def b1_room(night=False):
    b = rect(0, 0, W, 640, "#7a6a52") + "".join(rect(x, 0, 14, 640, "#6a5a44") for x in range(20, W, 80))
    b += rect(0, 570, W, 70, "#00000030") + vgrad(0, 640, W, 260, "#4a3020", "#1c1210")
    return b


def katya_reading():
    b = b1_room()
    b += window(1160, 150, 260, 280, sky=("#dfe6ee", "#f4f0e6"), rain=False, curtain=None, garden=False)
    b += glow(1290, 300, 500, "#fff0c8", .35)
    b += rect(380, 440, 520, 20, "#7a5a36", 4) + rect(400, 460, 18, 180, "#5a3e22") + rect(860, 460, 18, 180, "#5a3e22")
    b += rect(560, 424, 110, 16, "#8a2a2a", 2) + rect(568, 414, 94, 12, "#efe6d2", 2)
    b += b1_chair(1020, 840, 1.3)
    b += child(760, 810, 1.55, -1, "#b05a5a", "#c89048", arm=[(10, 60), (-60, 60)])
    b += goryanchikov(450, 830, 1.5, 1, arm=[(14, 60), (80, 70)], arm2=[(-4, 62), (26, 90)], tilt=3, **FREE)
    b += peasantwoman(1280, 880, 1.2, -1)[0:0]
    b += rect(60, 200, 90, 130, "#c7b080", 4) + rect(70, 210, 70, 110, "#5a4a5a")    # icon
    b += tallow(140, 340, .9)
    return b


def landlady_basket():
    b = rect(0, 0, W, 640, "#6a6458") + "".join(rect(x, 0, 12, 640, "#5a5448") for x in range(30, W, 90))
    b += vgrad(0, 640, W, 260, "#3a2a22", "#161012")
    b += window(1200, 140, 220, 260, sky=("#8090b0", "#c8d0e0"), rain=False, curtain=None, garden=False) + rect(1190, 140, 240, 20, "#e8eef6", 4, op(.7))
    b += rect(60, 440, 380, 24, "#6a4a2a", 4) + rect(80, 464, 16, 176, "#4a3420") + rect(400, 464, 16, 176, "#4a3420")
    b += rect(60, 560, 380, 8, "#3a2a1e")
    b += "".join(rect(100 + i * 70, 400 - i % 2 * 6, 64, 40, "#b8a888", 3) for i in range(4))
    b += peasantwoman(740, 840, 1.5, -1, dress="#4a4048", arm=[(-10, 70), (-70, 90)])
    b += ell(580, 770, 70, 22, "#8a6a3a") + path("M520 770 Q580 700 640 770", "none", "#6a4a24", 8) + ell(580, 748, 52, 12, "#efe6d2", op(.9))
    b += man(380, 850, 1.5, 1, coat="#4a3a32", trousers="#2a2420", hair="#3a2a1a", beard=("#3a2a1a", 22), arm=[(14, 60), (80, 90)])
    b += child(1010, 850, 1.7, 1, "#8a5a5a", "#c89048", arm=[(10, 60), (22, 90)])[0:0]
    b += g(child(0, 0, 1, 1, "#8a5a5a", "#c89048", arm=[(10, 60), (30, 30)]), 1050, 850, 1.7, -1)
    return b


# ---------------------------------------------------------------- I.1
def b1_barrack_group():
    return ""


def barrack_locked():
    b = b1_barrack()
    b += stove(800, 640, .9)[0:0]
    for x in (250, 800, 1300):
        b += tallow(x, 420, 1.1)
    b += glow(800, 400, 800, "#ffb04a", .25)
    b += b1_smoke(3, 0, W, 120, 500, 18)
    # men on the plank beds
    b += convict(260, 620, 1.1, 1, sit=True, coat=CONV2, hair="#2a1a10", style="bald", arm=[(14, 60), (60, 70)])
    b += convict(520, 620, 1.1, -1, sit=True, beard=("#3a2a1a", 30))
    b += akim(900, 620, 1.1, 1, sit=True, arm=[(14, 70), (50, 40)])
    b += convict(1200, 620, 1.1, -1, sit=True, hair="#5a3a22", moust="#5a3a22")
    b += convict(1420, 620, 1.1, 1, sit=True, hair="#222")
    # foreground: Goryanchikov sits on his three boards, others pace
    b += plank_bed(520, 880, 640, 1.2)
    b += goryanchikov(480, 850, 1.45, 1, sit=True, arm=[(14, 70), (70, 70)], tilt=5)
    b += petrov(1150, 880, 1.3, -1, arm=[(30, 40), (60, 10)]) + sirotkin(1380, 880, 1.2, 1)
    return b


def entering_prison():
    b = b1_dusk_sky("#3a4468", "#a07a82", "#e8a870") + b1_stars(5, 25)
    b += snow_ground(600, 4, ("#b8c4d6", "#9aa8be"))
    b += barrack_wall("#6e5f4c", 600)[0:0]
    b += rect(700, 160, 900, 440, "#5a4a3a") + rect(700, 160, 900, 24, "#e8eef6") + rect(1000, 330, 160, 270, "#3a2a1e") + rect(1010, 340, 140, 250, "#2a1c14") + glow(1080, 460, 260, "#ffb050", .45)
    b += window_barred(760, 260, 150, 110, True) + window_barred(1260, 260, 150, 110, True)
    b += palisade(0, 700, 600, 300)
    b += snowfall(3, 80, .6)
    b += rect(1020, 440, 120, 160, "#ffb860", 0, op(.35))
    b += sergeant(1180, 700, 1.45, -1, arm=[(30, 40), (70, 20)], moust="#2a1c14")
    b += g(rect(-4, -300, 8, 300, "#2a1a10"), 1260, 700, 1, 1)[0:0]
    b += goryanchikov(760, 780, 1.5, 1, coat="#6a6a60", trousers="#4a4c44", chained=False, arm=[(10, 70), (30, 120)])
    b += soldier(450, 760, 1.35, -1)
    b += convict(1400, 640, 1.0, -1) + convict(1500, 650, 1.0, -1)
    return b


def kinds_of_convicts():
    b = sky_winter("#9aa4b4", "#cfd4de", "#efe8dc", 460) + snow_ground(420, 6)
    b += rect(0, 220, W, 230, "#5a4a3a") + rect(0, 220, W, 20, "#e8eef6") + "".join(window_barred(80 + 330 * i, 290, 130, 90) for i in range(5))
    b += rect(0, 440, W, 24, "#8a7e72", 0, op(.5))
    b += orlov(330, 860, 1.7, 1, arm=[(30, 40), (70, 20)]) + baklushin(560, 800, 1.45, -1, arm=[(10, 60), (-30, 50)]) + skuratov(780, 830, 1.5, 1, arm=[(10, 60), (50, 40)])
    b += akim(1010, 820, 1.5, -1) + gazin(1230, 870, 1.6, -1, arm=[(30, 30), (80, 10)])
    b += convict(1470, 820, 1.4, -1, hair="#222", moust="#222")
    b += petrov(110, 800, 1.45, 1)
    return b


def vanity_formalists():
    b = sky_winter("#b8c4d6", "#dfe4ec", "#f4ecdc", 460) + snow_ground(430, 7, ("#e8eef4", "#cdd6e2"))
    b += rect(0, 250, W, 190, "#6e5f4c") + rect(0, 250, W, 18, "#e8eef6") + "".join(window_barred(120 + 320 * i, 310, 120, 80) for i in range(5))
    b += glow(1300, 120, 300, "#fff2d0", .4)
    b += petrov(300, 840, 1.6, 1, arm=[(30, 20), (50, -30)], arm2=[(-8, 62), (-20, 60)])
    b += baklushin(640, 790, 1.45, 1, arm=[(10, 60), (40, 50)], arm2=[(30, 30), (60, 50)])
    b += orlov(980, 850, 1.6, -1, arm=[(14, 50), (30, 70)], arm2=[(-14, 40), (-30, 70)])
    b += skuratov(1230, 800, 1.45, -1, arm=[(30, 30), (60, 50)]) + sirotkin(1450, 770, 1.3, -1, tilt=-6)
    return b


def gossip_barrack():
    b = b1_barrack()
    b += stove(300, 640, 1.2) + glow(300, 500, 500, "#ff8a30", .3)
    b += tallow(800, 440, 1.1) + tallow(1300, 440, 1.1) + glow(900, 400, 900, "#ffb04a", .22) + b1_smoke(8, 0, W, 100, 450, 14)
    b += plank_bed(1000, 880, 800, 1.1)
    b += convict(640, 640, 1.2, 1, sit=True, hair="#222", moust="#222", arm=[(14, 60), (80, 40)])
    b += skuratov(860, 640, 1.2, -1, sit=True, arm=[(30, 40), (60, 10)])
    b += convict(1070, 640, 1.2, -1, sit=True, hair="#5a3a22", beard=("#5a3a22", 28), tilt=5)
    b += isai(1300, 880, 1.45, -1, arm=[(20, 60), (40, 30)])
    b += akim(520, 880, 1.45, 1) 
    b += goryanchikov(1500, 880, 1.2, -1, tilt=6)
    return b


def rods_walk():
    b = sky_winter("#8a98b0", "#c9d0dc", "#ece4d6", 500) + snow_ground(440, 9)
    b += rect(0, 240, W, 200, "#5a4a3a") + rect(0, 240, W, 16, "#e8eef6") + "".join(window_barred(100 + 300 * i, 300, 120, 80) for i in range(5))
    b += palisade(0, W, 470, 120, "#3a2c20")[0:0]
    # silhouettes of onlookers at windows
    for i in range(5):
        b += g(circ(0, 0, 18, "#1a1418") + rect(-22, 14, 44, 40, "#1a1418", 10), 160 + 300 * i, 345, 1)
    # the line of soldiers and the convict walking away
    b += soldier(700, 760, 1.25, 1, coat="#3a3c40", trousers="#26282c", hair="#222", moust="#222")
    b += convict(930, 740, 1.3, 1, coat="#34323a", trousers="#262430", hair="#1a1a1a", tilt=6, chained=True)
    b += soldier(1160, 760, 1.25, 1, coat="#3a3c40", trousers="#26282c", hair="#222", moust="#222")
    b += sergeant(1400, 700, 1.1, -1, coat="#2a2c30", trousers="#1c1e22")
    b += goryanchikov(260, 850, 1.45, 1, tilt=5)
    b += convict(480, 800, 1.2, 1, hair="#222")
    b += snowfall(11, 40, .5)
    return b


def no_repentance():
    b = sky_winter("#8a98b0", "#c9d0dc", "#e6d8c8", 520) + snow_ground(520, 12)
    b += palisade(0, W, 560, 330, "#4a3a2c")
    b += rect(0, 540, W, 60, "#dfe6ee", 0, op(.8)) + ell(300, 600, 300, 28, "#f4f8fc") + ell(1250, 600, 360, 30, "#f4f8fc")
    b += rect(1160, 120, 340, 300, "#5a4a3a")[0:0]
    b += rect(940, 700, 200, 50, "#6a4a2a", 6) + rect(960, 750, 20, 60, "#4a3420") + rect(1100, 750, 20, 60, "#4a3420")
    b += convict(1040, 705, 1.55, -1, sit=True, hair="#3a2a1a", beard=("#3a2a1a", 36), coat=CONV2, arm=[(14, 70), (40, 50)])
    b += goryanchikov(420, 860, 1.5, 1, arm=[(14, 60), (60, 70)], arm2=[(-4, 62), (20, 90)])
    b += convict(1400, 780, 1.1, -1, hair="#222")
    b += snowfall(12, 70, .6)
    return b


def night_ravings():
    b = b1_barrack()
    b += rect(0, 0, W, H, "#080610", 0, op(.5))
    b += tallow(800, 400, 1.0) + glow(800, 420, 600, "#ffb04a", .25)
    # sleepers lying on plank beds: grey humps
    for x, y in ((220, 600), (480, 596), (760, 604), (1060, 596), (1330, 604)):
        b += ell(x, y - 30, 110, 32, "#4a4640") + circ(x - 90, y - 38, 24, SKIN2) + ell(x - 100, y - 54, 22, 12, "#241a14")
    b += plank_bed(380, 650, 700, 1) + plank_bed(1180, 650, 700, 1)
    b += plank_bed(900, 790, 760, 1.1)
    b += convict(700, 790, 1.45, 1, sit=True, hair="#222", coat=CONV2, arm=[(30, -20), (60, -70)], arm2=[(-10, 40), (30, -50)], tilt=-8)
    b += rect(560, 640, 260, 20, "#6a4a2a", 4)[0:0]
    b += convict(1100, 790, 1.3, -1, hair="#5a3a22", tilt=7, sit=True, arm=[(14, 60), (40, 40)])
    return b


def labour_hated():
    b = sky_winter("#8a98b0", "#c4ccd8", "#e6dcd0", 480)
    b += hill(430, "#aab4c6", 3, 20) + hill(480, "#c8d0dc", 5, 14)
    b += rect(0, 540, W, 360, "#e8eef4") + ell(800, 560, 900, 70, "#cdd6e2", op(.7)) + ell(700, 560, 700, 24, "#8aa0b8")
    b += rect(0, 540, W, 30, "#7a8aa0", 0, op(.4))
    # log being hauled
    b += rect(430, 770, 760, 54, "#6a4a2a", 20) + circ(430, 797, 27, "#a07a4a") + circ(1190, 797, 27, "#a07a4a")
    for i, (x, f) in enumerate(((340, 1), (520, 1), (760, 1), (1000, 1), (1250, 1))):
        b += convict(x, 840 + (i % 2) * 20, 1.3, 1 if i < 4 else -1, arm=[(20, 60), (40, 125)], arm2=[(10, 60), (30, 125)], tilt=8)
    b += soldier(1450, 610, 1.1, -1) + soldier(130, 620, 1.0, 1)
    b += snowfall(14, 60, .5)
    return b


def prison_trades():
    b = b1_barrack()
    b += tallow(520, 440, 1.2) + tallow(1180, 440, 1.2) + glow(800, 400, 900, "#ffb04a", .28)
    b += plank_bed(520, 700, 780, 1.2)
    b += convict(420, 700, 1.5, 1, sit=True, hair="#3a2a1a", beard=("#3a2a1a", 24), arm=[(30, 60), (70, 90)], arm2=[(10, 60), (60, 90)])
    b += path("M440 600 q40 10 70 -20 q40 30 80 0 l10 40 l-170 20 Z", "#6a5a48")
    b += table(1050, 640, 300, 160, "#6a4a2a")[0:0] if False else rect(900, 650, 340, 18, "#7a5a36", 4) + rect(920, 668, 14, 180, "#5a3e22") + rect(1190, 668, 14, 180, "#5a3e22")
    b += rect(980, 610, 60, 40, "#9a8a6a", 4) + rect(1060, 618, 50, 32, "#cfc0a0", 4) + circ(1150, 630, 20, "#c08a3a")
    b += isai(1050, 880, 1.45, 1, arm=[(30, 40), (70, 20)])
    b += baklushin(1380, 880, 1.45, -1, arm=[(20, 60), (50, 50)])
    b += goryanchikov(150, 880, 1.3, 1)
    return b


def alms_kalaches():
    b = sky_winter("#a8b4c4", "#d8dce4", "#f0e8da", 480) + snow_ground(480, 15)
    b += rect(0, 200, 640, 280, "#5a4a3a") + rect(0, 200, 640, 18, "#e8eef6") + window_barred(120, 270, 130, 90) + window_barred(380, 270, 130, 90)
    b += palisade(640, W, 520, 280, "#4a3a2c") + gate(1000, 520, 1.1)[0:0]
    b += rect(760, 400, 320, 300, "#6a5240", 0, op(0))
    # table plank with kalaches
    b += rect(250, 700, 700, 20, "#8a6a3c", 4) + rect(280, 720, 18, 150, "#5a3e22") + rect(900, 720, 18, 150, "#5a3e22")
    for x in (380, 520, 680, 820):
        b += ell(x, 688, 56, 22, "#d29a4a") + ell(x, 678, 40, 12, "#e8b868") + circ(x, 683, 12, "#8a5a2a")
    b += path("M660 650 L760 650 L770 690 L650 690 Z", "#e8b868")[0:0]
    b += peasantwoman(1330, 860, 1.55, -1, arm=[(-20, 50), (-60, 80)], dress="#7a5a6a") + rect(1150, 690, 90, 40, "#c8a870", 6) + path("M1150 690 Q1195 640 1240 690", "none", "#8a6a3a", 7)
    b += ell(1195, 690, 40, 10, "#efe6d2")
    b += convict(150, 860, 1.45, 1, arm=[(30, 40), (60, 20)]) + orlov(1050, 850, 1.45, 1, arm=[(30, 40), (50, 30)])
    b += g(rect(-4, -4, 8, 8, "#fff"), 0, 0)[0:0]
    b += sirotkin(560, 880, 1.4, 1, hair="#c8a860", arm=[(30, 50), (50, 20)]) + goryanchikov(780, 880, 1.45, -1, arm=[(30, 60), (60, 80)])
    return b


_F = {n: f for n, f in globals().items() if callable(f)}
def _fn(name):
    return _F[name] if name in _F else getattr(HK, name)

SCENES_1 = [
    ("I.0", 1, "101_siberian_town", (lambda: HK.siberian_town())),
    ("I.0", 2, "102_gvozdikov_lessons", gvozdikov_lessons),
    ("I.0", 3, "103_katya_reading", katya_reading),
    ("I.0", 4, "104_landlady_basket", landlady_basket),
    ("I.0", 5, "105_notebook_night", (lambda: HK.notebook_night())),
    ("I.1", 1, "106_rampart_chinks", (lambda: HK.rampart_chinks())),
    ("I.1", 2, "107_yard_hexagon", (lambda: HK.yard_hexagon())),
    ("I.1", 3, "108_barrack_locked", barrack_locked),
    ("I.1", 5, "109_entering_prison", entering_prison),
    ("I.1", 6, "110_kinds_of_convicts", kinds_of_convicts),
    ("I.1", 7, "111_vanity_formalists", vanity_formalists),
    ("I.1", 8, "112_gossip_barrack", gossip_barrack),
    ("I.1", 9, "113_rods_walk", rods_walk),
    ("I.1", 10, "114_no_repentance", no_repentance),
    ("I.1", 11, "115_night_ravings", night_ravings),
    ("I.1", 13, "116_labour_hated", labour_hated),
    ("I.1", 14, "117_prison_trades", prison_trades),
    ("I.1", 15, "118_stolen_bible", (lambda: HK.stolen_bible())),
    ("I.1", 16, "119_alms_kalaches", alms_kalaches),
]

PART_ART_1 = {"I.0": "101_siberian_town", "I.1": "107_yard_hexagon"}

FIGURES_1 = [
    {"part": "I.0", "after": 1, "art": "101_siberian_town", "caption": "A small Siberian town of wooden houses and two churches", "caption_ru": "Маленький сибирский городок с двумя церквами"},
    {"part": "I.0", "after": 3, "art": "103_katya_reading", "caption": "Goryanchikov teaching little Katya to read", "caption_ru": "Горянчиков учит маленькую Катю читать"},
    {"part": "I.0", "after": 5, "art": "105_notebook_night", "caption": "The dead man's notebook, \"Scenes from the House of the Dead\"", "caption_ru": "Тетрадь покойного: «Сцены из Мёртвого дома»"},
    {"part": "I.1", "after": 2, "art": "107_yard_hexagon", "caption": "The prison yard in winter", "caption_ru": "Двор острога зимой"},
    {"part": "I.1", "after": 5, "art": "109_entering_prison", "caption": "December dusk: the door of the prison opens", "caption_ru": "Декабрьские сумерки: дверь острога отворяется"},
    {"part": "I.1", "after": 8, "art": "112_gossip_barrack", "caption": "Gossip in the barrack", "caption_ru": "Сплетни в казарме"},
    {"part": "I.1", "after": 11, "art": "115_night_ravings", "caption": "Night in the barrack", "caption_ru": "Ночь в казарме"},
    {"part": "I.1", "after": 15, "art": "118_stolen_bible", "caption": "The chest, and the stolen Bible", "caption_ru": "Сундук и украденное Евангелие"},
]

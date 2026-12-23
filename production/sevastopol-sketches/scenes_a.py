#!/usr/bin/env python3
"""Pictures for «Sevastopol in December» and the first part of «Sevastopol in May» (parts I, II.1-II.9)."""
from sevlib import *


def steamer(x, y, s=1.0, flip=1):
    b = path("M-200 0 L200 0 L160 40 L-170 40 Z", "#2a2a30") + rect(-120, -40, 240, 40, "#d8d2c0") + rect(-60, -100, 50, 60, "#d8d2c0") + rect(-40, -190, 28, 90, "#2a2a30") + rect(60, -130, 60, 90, "#d8d2c0")
    return g(b + smoke(3, -26, -190, 5, "#9a9aa0", .6, .9), x, y, s, flip)


def firewood(x, y, s=1.0):
    return g("".join(rect(-90 + k * 6, -20 * (k + 1), 180, 20, "#7a5a38" if k % 2 else "#6a4a2c", 3) for k in range(4)), x, y, s)


# ---------------------------------------------------------------- Sevastopol in December (I)
def d01_dawn_pier():
    b = bay("dawn", 430) + shore(700, "#6a6252", "#4a4236") + steamer(1180, 640, .8) + firewood(300, 760, 1.3) + firewood(520, 790, 1.0)
    b += "".join(g(rect(-34, -40, 68, 40, "#e6dfc8", 5), 700 + k * 90, 790 - (k % 2) * 6, 1.0) for k in range(4))
    b += P("sold", 420, 860, 1.25) + P("sold", 900, 840, 1.1, -1) + P("sail", 1020, 870, 1.2, -1)
    return b


def d02_crossing_bay():
    b = bay("day", 430) + ship(1180, 520, .85, -1, "#2a2a30") + ship(330, 580, .7, 1)
    b += g(path("M-210 0 L210 0 L170 50 L-170 50 Z", "#5a3e2a") + rect(-180, -6, 360, 10, "#8a6a44") + line(-120, -10, -260, 30, "#3a2a1c", 8) + line(120, -10, 260, 30, "#3a2a1c", 8), 800, 760, 1.3)
    b += P("sail", 660, 760, 1.15, 1, sit=True, seat="#5a3e2a") + P("boy", 960, 760, 1.15, -1) + P("sail", 840, 760, 1.0, 1, sit=True, seat="#5a3e2a") * 0
    return b


def d03_quay_square():
    b = sky("day", 360, 3) + town_far(430, 0, 1600, "#e0d6c0", 9, False) + vgrad(0, 430, W, 470, "#b8ae98", "#7a7060")
    b += "".join(rect(60 + k * 280, 470, 100, 8, "#8a8070") for k in range(6)) + rect(0, 560, W, 14, "#9a9078")
    b += "".join(g(circ(0, -14, 14, "#6a5a4a"), 300 + k * 90, 650 + (k % 2) * 30, 1.0) for k in range(5))
    b += P("sold", 260, 860, 1.3) + P("sail", 560, 820, 1.2, -1) + P("wom", 840, 870, 1.35, 1, dress="#7a4a54") + P("sold", 1120, 830, 1.2, -1) + P("sail", 1360, 860, 1.3)
    b += g(ell(0, -30, 56, 40, "#d9a85a") + ell(0, -50, 36, 20, "#e8c27a"), 940, 800, 1.0)
    return b


def d04_hospital_soldier():
    b = hospital_hall(4, 2) + glow(560, 560, 400, "#ffcf80", .25)
    b += rect(380, 560, 360, 20, "#4a3a2a", 4) + rect(400, 580, 14, 140, "#2a1e14") + rect(706, 580, 14, 140, "#2a1e14") + P("sold", 540, 590, 1.5, 1, sit=True, coat="#8a8a80", style="short")
    b += P("off", 1080, 860, 1.4, -1, coat="#5a5a52") + bundle(360, 740, 1.0)
    return b


def d05_hospital_wards():
    b = hospital_hall(5, 3)
    b += P("wom", 800, 880, 1.7, 1, dress="#5a5a64") + cot(1180, 860, 1.5, True, True, -1) + P("sold", 420, 880, 1.4, 1, coat="#8a8a80", arm=[(30, 40), (60, 60)])
    return b


def d06_operating_room():
    b = wall("#8a8a78", "#7a7a68", "#3a2e24", 640) + glow(800, 380, 700, "#ffe0a0", .35) + rect(1100, 160, 260, 300, "#2a3a56", 6) + glow(1230, 300, 300, "#9ab0d0", .3)
    b += rect(520, 540, 520, 24, "#c8c4b4", 5) + rect(560, 564, 20, 160, "#8a8478") + rect(980, 564, 20, 160, "#8a8478") + lying(780, 530, 1.5, 1, "#c4c2b4")
    b += P("doc", 640, 860, 1.7, 1, arm=[(40, 60), (70, 40)]) + P("doc", 960, 860, 1.7, -1, arm=[(40, 60), (60, 70)])
    b += "".join(path(f"M{x} 640 l30 0 l-6 40 l-18 0 Z", "#ffffff", e=op(.0)) for x in (0,))
    return b


def d07_street_tavern():
    b = street("day", False, 4) + rect(1000, 440, 360, 280, "#8a5a44") + rect(1020, 470, 130, 160, "#ffc873") + glow(1100, 560, 260, "#ffc873", .4) + rect(760, 420, 12, 80, "#2a2a2a") + rect(760, 420, 120, 38, "#c8a050")
    b += table2(430, 700, 420, 150) + bottle(360, 700, 1.0) + bottle(420, 700, .9, "#6a2a2a")
    b += P("nav", 300, 700, 1.6, 1, sit=True, hair="#d8c488", arm=[(40, 70), (80, 60)]) + P("off", 560, 700, 1.6, -1, sit=True) + P("sold", 1180, 880, 1.4, -1)
    return b


def d08_inn_corner():
    b = room_bg("#7a6a50", "#6a5a42", "#3a2a1e", False, 8, True) + table2(780, 600, 620, 190, "#6a4a30") + plate(640, 592, "#b8602c", 1.0) + plate(920, 596, "#b8602c", 1.0) + bottle(780, 600, 1.1, "#4a5a2a")
    b += P("off", 460, 740, 1.7, 1, sit=True, arm=[(40, 60), (90, 40)]) + P("off", 1100, 740, 1.7, -1, sit=True, hair="#d8c080", arm=[(40, 50), (70, 20)]) + lamp(780, 420, 1.0, "#a8602c") * 0
    b += glow(780, 260, 500, "#ffc873", .3)
    return b


def d09_ruined_street():
    b = street("overcast", True, 5, "#5a5246") + ell(300, 820, 260, 24, "#2a2220", op(.4)) + ell(1220, 840, 300, 26, "#2a2220", op(.4))
    b += stretcher(560, 840, 1.15, 1) + P("wom", 1180, 860, 1.45, -1, dress="#5a4a4a") + smoke(9, 820, 470, 4, "#8a8a90", .35, 1.0)
    return b


def d10_mud_slope():
    b = sky("overcast", 360, 5) + clouds(5, 7, 40, 260, "#d0d0d0", .5) + hill(330, "#6a644e", 5, 40) + vgrad(0, 360, W, 540, "#5e5238", "#2e2418")
    b += "".join(ell(120 + k * 210, 560 + (k * 70) % 260, 110, 20, "#3a2c1e", op(.65)) for k in range(8)) + earthwork(900, 1500, 450, 80, "#6a5a3c") + cannon(1100, 660, 1.2, -1) + cannon(380, 800, 1.1, 1, "#3a3a40")
    b += P("sold", 760, 860, 1.4, -1) + rifle(790, 860, 1.4, -1) + smoke(2, 1450, 430, 4, "#8a8a90", .4, 1.0)
    return b


def d11_fourth_bastion():
    b = parapet_scene("overcast", 440, True, True, 2, 7, True, False, False) + deck(760) * 0
    b += cannon(1080, 700, 1.5, -1) + P("nav", 760, 700, 1.5, 1, sit=True, seat=None, hair="#c8a468", arm=[(40, 60), (70, 40)])
    b += "".join(P("sail", 220 + k * 130, 870, 1.3, 1 if k % 2 else -1, sit=(k % 2 == 0), seat="#5a3e2a") for k in range(3))
    b += cards(420, 870, 1.0)
    return b


def d12_gun_fires():
    b = parapet_scene("smoky", 440, True, True, 1, 8, True, False, False)
    b += cannon(980, 700, 1.7, -1) + smoke(12, 640, 640, 6, "#e4e0d8", .8, 1.4) + glow(700, 640, 200, "#ffd890", .6)
    b += lying(380, 840, 1.2, 1) + P("sail", 200, 860, 1.4, 1) + P("sail", 560, 860, 1.4, -1) + P("nav", 1300, 860, 1.5, -1, hair="#c8a468", arm=[(40, 60), (50, 30)])
    return b


def d13_homeward_sunset():
    b = bay("sunset", 440) + shore(740, "#7a6a50") + ship(1150, 560, .6, -1) + ship(420, 600, .5, 1)
    b += rect(940, 640, 300, 12, "#c8b890") + "".join(rect(950 + k * 60, 570, 10, 70, "#e8dec4") for k in range(5)) + path("M930 570 L1090 520 L1250 570 Z", "#7a4a3a")
    b += P("off", 380, 880, 1.5, 1, coat="#5a5a52") + P("kal", 640, 870, 1.4, -1) + P("wom", 1360, 880, 1.45, 1, dress="#7a5a64")
    b += smoke(7, 1330, 470, 3, "#8a8a98", .35, .8) + flashes(7, 2, 440, 470, "#ffb060", 100, 400, .5)
    return b


# ---------------------------------------------------------------- Sevastopol in May: 1-9
def m01a_fortress_view():
    b = sky("evening", 400, 2) + hill(380, "#8a9a68", 2, 40) + vgrad(0, 400, W, 500, "#7a8a58", "#4a5a38") + hill(470, "#6a7a54", 8, 20)
    b += "".join(g(path("M-50 0 L0 -64 L50 0 Z", "#e8e2d0") + rect(-50, 0, 100, 5, "#bdb7a4"), 140 + k * 130, 600 + (k % 3) * 26, 1.1) for k in range(6))
    b += earthwork(900, 1700, 600, 100, "#c8a870", True) + cannon(1260, 760, 1.0, -1) + smoke(5, 1020, 560, 5, "#dad4c8", .5, 1.2) + flashes(5, 2, 580, 640, "#ffb050", 900, 1500, .6)
    b += P("fr", 380, 870, 1.3, 1) + silhouette(1480, 790, .8, -1)
    return b


def m02a_boulevard_walk():
    b = boulevard("evening", 3) + P("mikh", 520, 860, 1.7, 1) + P("kal", 1000, 840, 1.45, -1) + P("wom", 1250, 850, 1.35, -1, dress="#a86a70") + P("off", 190, 840, 1.3, 1)
    return b


def m02b_letter_home():
    b = room_bg("#a89870", "#988860", "#5a4030", False, 3, True, sky_t="day") + table2(780, 560, 520, 190, "#7a5a3a") + note(740, 546, 1.4) + samovar(980, 560, .8)
    b += P("wom", 560, 800, 1.6, 1, dress="#7a8aa8", arm=[(40, 60), (70, 40)]) + P("civ", 1120, 810, 1.6, -1, sit=True, seat="#5a3a24") + lamp(780, 560, .8, "#c8603c")
    return b


def m02c_pale_friend():
    b = sky("evening", 420, 4) + hill(400, "#7a8a58", 4, 30) + vgrad(0, 420, W, 480, "#9a8a5a", "#6a5a3a") + path("M520 900 C640 700 760 600 860 470 L940 470 C900 620 940 780 1100 900 Z", "#c8b480")
    b += tree(300, 640, 400, "#3a2a1c", ("#4a6a3a", "#5a7a44", "#3f5a34"), 5) + tree(1300, 620, 420, "#3a2a1c", ("#4a6a3a", "#5a7a44", "#3f5a34"), 6)
    b += glow(1200, 400, 360, "#ffb0a0", .35) + rect(1080, 330, 240, 180, "#e8dcc4") + path("M1060 330 L1200 250 L1340 330 Z", "#8a4a3a") + rect(1180, 400, 50, 110, "#4a3a2a") * 0
    b += P("mikh", 740, 860, 1.7, 1, arm=[(20, 70), (40, 50)])
    return b


def m02d_daydream():
    b = street("evening", False, 6, "#8a7a5a") + glow(1250, 350, 500, "#ffd9a0", .35)
    b += P("mikh", 640, 860, 1.7, 1, arm=[(14, 66), (20, 116)]) + silhouette(1050, 760, .7, -1, "#5a4a4a", False) + silhouette(1180, 780, .8, -1, "#5a4a4a", False) + silhouette(1310, 800, .9, -1, "#5a4a4a", False)
    b += glow(560, 380, 280, "#ffe8a0", .25)
    return b


def m03a_boulevard_band():
    b = boulevard("evening", 5, True, True) + P("off", 250, 850, 1.4, 1) + P("kal", 700, 860, 1.5, 1) + P("wom", 1000, 850, 1.4, -1, dress="#b86a70") + P("wom", 1160, 860, 1.35, -1, dress="#6a7aa8") + P("off", 1420, 850, 1.4, -1)
    return b


def m03b_vanity_reflection():
    b = boulevard("day", 7, False, False) + P("mikh", 560, 870, 1.8, 1, coat="#5a594a") + P("kal", 1060, 840, 1.45, -1) + P("gal", 1240, 850, 1.45, -1) + P("wom", 1420, 850, 1.3, -1, dress="#a86a70")
    return b


def m03c_circle_of_aristocrats():
    b = boulevard("day", 8, False, False)
    b += P("mikh", 330, 870, 1.8, 1) + P("kal", 800, 850, 1.55, -1, arm=[(30, 60), (50, 30)]) + P("gal", 1010, 850, 1.55, -1) + P("prask", 1230, 850, 1.5, -1) + P("off", 1440, 850, 1.45, -1, coat="#37405e")
    return b


def m03d_walk_with_girl():
    b = boulevard("evening", 9, False, False) + P("kal", 420, 870, 1.55, 1) + P("gal", 640, 870, 1.55, 1) + P("prask", 860, 870, 1.5, 1) + P("mikh", 1060, 870, 1.55, 1)
    b += P("wom", 1330, 860, 1.4, -1, dress="#b8383c") + P("pest", 180, 860, 1.4, 1)
    return b


def m04a_mikhailov_room():
    b = room_bg("#9a8a6a", "#8a7a5a", "#5a4a38", False, 4, True) + rect(1000, 560, 360, 18, "#6a4a30") + bundle(1180, 556, 1.4) + rect(1100, 580, 14, 120, "#4a3220") + rect(1280, 580, 14, 120, "#4a3220")
    b += bed2(380, 700, 1.1, 1, "#7a6a4a") + P("mikh", 760, 870, 1.8, 1) + glow(1180, 300, 300, "#ffe0a0", .2)
    return b


def m04b_the_letter():
    b = room_bg("#6a5c44", "#5a4c36", "#3a2a1e", True, 5, True) + table2(780, 560, 500, 170, "#6a4a30") + candle(780, 556, 1.6) + note(660, 548, 1.4) + glow(780, 360, 600, "#ffc873", .3)
    b += P("mikh", 520, 800, 1.7, 1, sit=True, seat="#4a3220", arm=[(30, 70), (90, 70)]) + icon(1260, 420, 1.0)
    return b


def m04c_farewell_porch():
    b = porch_night(6) + P("nik", 780, 870, 1.8, 1, coat="#5a5040") + P("mikh", 960, 870, 1.8, -1) + P("wom", 1260, 870, 1.5, -1, dress="#4a3a3a") + glow(780, 600, 400, "#ffc873", .25)
    return b


def m04d_march_to_bastion():
    b = sky("dusk", 440, 7) + hills_far(440, ("#2a3042", "#222838"), 7) + vgrad(0, 440, W, 460, "#5a4a3a", "#2a2018") + earthwork(900, 1700, 460, 80, "#3a2c20") + smoke(3, 1300, 440, 4, "#4a4a58", .5, 1.0)
    b += "".join(silhouette(180 + k * 120, 700 + (k % 3) * 36, 1.0 + (k % 3) * .1, 1, "#1c1c24") for k in range(10)) + P("mikh", 120, 880, 1.7, 1)
    return b


def m05a_kalugin_room():
    b = room_bg("#8a7a56", "#7a6a48", "#5a3a2e", False, 3, True) + piano(380, 760, 1.1) + table2(1060, 600, 480, 180, "#6a4a30") + samovar(1060, 600, .9) + cup(920, 598, 1.0) + cup(1200, 598, 1.0)
    b += P("kal", 760, 870, 1.6, 1, arm=[(20, 60), (40, 40)]) + P("gal", 1380, 870, 1.55, -1) + P("prask", 600, 870, 1.5, 1, sit=False)
    return b


def m05b_song_and_tea():
    b = room_bg("#5a4a3a", "#4a3a2c", "#3a281e", True, 4, True) + piano(520, 780, 1.2) + lamp(520, 520, .9, "#c8603c") + glow(560, 420, 600, "#ffc873", .3)
    b += P("gal", 720, 870, 1.6, -1, sit=True, seat="#3a2a1e") + P("prask", 960, 870, 1.55, -1) + P("kal", 1280, 870, 1.5, -1, arm=[(30, 60), (40, 50)]) + cup(1180, 760, 1.2) * 0
    return b


def m05c_officer_at_door():
    b = room_bg("#7a6a4c", "#6a5a3e", "#4a3022", True, 5, True) + table2(1100, 580, 400, 170) + lamp(1100, 580, 1.0, "#c8603c") + glow(1100, 380, 560, "#ffc873", .3)
    b += P("mikh", 600, 870, 1.8, 1, coat="#5a594a", arm=[(14, 66), (24, 100)]) + P("kal", 1000, 870, 1.5, 1, sit=False) + P("gal", 1280, 870, 1.5, -1)
    return b


def m05d_window_watching_shells():
    b = sky("night", 900, 3) + shells(3, 7, 40, 560) + flashes(3, 5, 300, 560, "#ffa040", 100, 1500, 1.0) + hill(560, "#14182a", 3, 30) + hill(620, "#0e1220", 5, 20)
    b += rect(0, 0, W, 130, "#2a1c14") + rect(0, 760, W, 140, "#2a1c14") + rect(0, 0, 130, H, "#2a1c14") + rect(1470, 0, 130, H, "#2a1c14") + rect(0, 740, W, 24, "#4a3626")
    b += P("kal", 560, 880, 1.7, 1, sit=False, arm=[(30, 40), (70, 60)]) + P("gal", 1010, 880, 1.7, 1)
    return b


def m05e_orderly_arrives():
    b = porch_night(8, True) + horse(420, 880, 1.2, 1, "#4a3022") + P("sold", 300, 880, 1.4, 1) + P("off", 900, 880, 1.6, 1, coat="#3a4a5e") + lantern(1180, 800, 1.2)
    return b


def m06a_dark_street_porch():
    b = porch_night(9, True) + shells(5, 3, 20, 200) + flashes(5, 3, 100, 300, "#ff9040", 0, 1600, 1.0)
    b += P("wom", 700, 880, 1.6, -1, dress="#4a3a3a") + P("nik", 900, 880, 1.7, -1, coat="#6a5e4c", tilt=6) + P("boy", 1080, 880, 1.2, -1) + stretcher(1330, 870, .8, -1) * 0
    return b


def m06b_porch_officers_carouse():
    b = porch_night(10, True) + shells(6, 3, 20, 200)
    b += P("nepsh" if False else "off", 700, 870, 1.65, 1, arm=[(40, 60), (70, 30)]) + P("pest", 880, 870, 1.6, 1) + P("prask", 1060, 870, 1.6, 1) + P("wom", 1300, 880, 1.5, -1, dress="#4a3a3a") + P("boy", 1440, 880, 1.2, -1)
    return b


def m07a_wounded_on_street():
    b = street("night", False, 8, "#2a2630") + flashes(7, 4, 150, 380, "#ff9040", 200, 1400, 1.0) + lantern(280, 700, 1.6)
    b += P("gal", 560, 880, 1.65, 1) + P("sold", 900, 880, 1.7, -1) + rifle(940, 880, 1.7, -1) + stretcher(1280, 850, .95, -1) + silhouette(150, 800, 1.0, 1, "#0e0e16")
    return b


def m07b_wounded_soldier_checked():
    b = street("night", False, 9, "#2a2630") + flashes(8, 3, 160, 380, "#ff9040", 200, 1400, 1.0) + lantern(1400, 720, 1.5)
    b += P("gal", 520, 880, 1.7, 1) + P("sold", 840, 880, 1.7, -1, arm=[(14, 60), (20, 40)]) + bandage(840, 880, 1.7, -1) * 0 + P("off", 1100, 880, 1.6, -1, coat="#5a5a52", arm=[(30, 50), (60, 40)]) + stretcher(1380, 850, .8, -1) * 0
    return b


def m08a_hospital_hall():
    b = hospital_hall(11, 3) + glow(800, 640, 900, "#ffcf80", .2)
    b += P("sis", 700, 880, 1.7, 1) + P("doc", 1000, 880, 1.7, -1) + stretcher(300, 840, .9, 1)
    return b


def m09a_kalugin_riding():
    b = sky("dusk", 440, 3) + shells(4, 4, 30, 330) + hills_far(440, ("#2a3042", "#222838"), 4) + vgrad(0, 440, W, 460, "#4a3e30", "#1e1610") + path("M0 900 C400 780 800 640 1200 560 L1300 590 C900 680 600 800 520 900 Z", "#6a5a44")
    b += horse(780, 780, 1.5, 1, "#4a2e1c") + P("kal", 740, 600, 1.1, 1, sit=True) * 0 + g(P("kal", 0, 0, 1.0, 1, sit=True, arm=[(30, 60), (60, 70)]), 760, 630, 1.0) + horse(380, 860, 1.1, 1, "#2a2a30") * 0 + P("sold", 1200, 640, .9, -1)
    return b


def m09b_trench_fear():
    b = trench("night", 3) + P("kal", 520, 880, 1.8, 1, tilt=-10, arm=[(20, 40), (40, 20)]) + P("nav", 1030, 880, 1.7, -1) + P("off", 1240, 880, 1.6, -1) + lantern(900, 640, 1.4)
    return b


def m09c_commander_bombproof():
    b = room_bg("#5a6aa0", "#4a5a90", "#4a3426", True, 3, False) + rect(1130, 150, 160, 160, "#e8e2d0") + circ(1210, 230, 60, "#f4f0e0") + line(1210, 230, 1210, 190, INK, 4) + line(1210, 230, 1240, 240, INK, 4)
    b += table2(700, 600, 480, 170) + lamp(700, 600, .8, "#c8603c") + bed2(1300, 780, 1.0, -1, "#4a3a5a") * 0 + icon(300, 420, 1.1) + glow(700, 420, 500, "#ffc873", .3)
    b += P("off", 420, 880, 1.7, 1, coat="#5a5a52", beard=None, moust="#c8c8c0", hair="#c8c8c0", wide=1.3) + P("kal", 1000, 880, 1.6, -1, arm=[(30, 60), (50, 30)]) + P("prask", 1230, 880, 1.55, -1)
    return b


def m09d_battery_inspection():
    b = parapet_scene("night", 480, True, True, 1, 4, True, True, False) + P("nav", 560, 880, 1.7, 1, hair="#c8a468", arm=[(40, 50), (70, 20)]) + P("kal", 820, 880, 1.7, 1) + P("off", 1220, 880, 1.65, -1, beard=("#6a4a2c", 70), tilt=-5)
    return b

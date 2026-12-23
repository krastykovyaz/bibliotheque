#!/usr/bin/env python3
"""Pictures for the end of «Sevastopol in May» (II.10-II.16) and «Sevastopol in August 1855» (III.1-III.27)."""
from sevlib import *
from scenes_a import steamer


def night_ground(hz=560):
    return vgrad(0, hz, W, H - hz, "#2a2218", "#0e0a08")


# ---------------------------------------------------------------- May 10-16
def m10a_trench_march():
    b = sky("night", 480, 4) + shells(4, 5, 30, 380) + flashes(4, 4, 330, 470, "#ffa040", 0, 1600, 1.1) + hills_far(480, ("#1a2038", "#141a2e"), 4) + night_ground(480)
    b += path("M0 900 C500 760 1000 640 1600 560 L1600 640 C1000 740 600 840 400 900 Z", "#3a2e22") + "".join(silhouette(150 + k * 125, 640 + (k % 4) * 52, .9 + (k % 4) * .1, 1, "#0e0e16") for k in range(11))
    b += P("mikh", 330, 880, 1.6, 1) + P("kal", 1280, 760, 1.2, -1)
    return b


def m10b_blindage():
    b = log_shelter(4) + table2(800, 600, 460, 150, "#5a3e26") + candle(800, 596, 1.5) + glow(800, 400, 640, "#ffc873", .35) + bench(1160, 760, 320)
    b += P("kal", 460, 880, 1.7, 1, arm=[(30, 60), (60, 40)]) + P("off", 1120, 740, 1.6, -1, sit=True, coat="#5a5a52", arm=[(30, 70), (60, 80)]) + icon(250, 380, .9)
    return b


def m11a_wall():
    b = sky("night", 440, 6) + flashes(6, 4, 300, 440, "#ffa040", 0, 1600, 1.0) + shells(6, 4, 30, 320) + night_ground(440) + path("M0 620 L1600 600 L1600 660 L0 680 Z", "#4a4034") + tufts(4, 640, 900, 60, "#1e2a1a")
    b += "".join(silhouette(130 + k * 135, 760 + (k % 3) * 28, 1.0, 1, "#0e0e16") for k in range(10)) * 0
    b += "".join(g(ell(0, -22, 70, 20, "#0e0e16") + circ(60, -30, 14, "#0e0e16"), 120 + k * 150, 800 + (k % 3) * 30, 1.0, 1 if k % 2 else -1) for k in range(10))
    b += P("pest", 1250, 880, 1.5, -1, arm=[(30, 40), (70, 20)]) + P("mikh", 440, 880, 1.7, 1)
    return b


def m11b_assault():
    b = sky("night", 500, 7) + flashes(7, 7, 260, 480, "#ffb050", 0, 1600, 1.2) + smoke(7, 500, 520, 6, "#4a4a58", .5, 1.6) + smoke(8, 1200, 520, 6, "#4a4a58", .5, 1.6) + night_ground(500)
    b += "".join(silhouette(180 + k * 130, 700 + (k % 5) * 40, 1.0 + (k % 5) * .06, 1, "#0a0a12", True, True) for k in range(11)) + P("pest", 800, 870, 1.55, 1, arm=[(30, 40), (70, 0)])
    return b


def m12a_kalugin_room():
    b = room_bg("#5a4a3a", "#4a3a2c", "#3a281e", True, 3, True) + bed2(520, 760, 1.6, 1, "#6a5a7a") + candle(1060, 640, 1.4) + table2(1060, 650, 240, 150) + glow(900, 440, 700, "#ffc873", .3)
    b += P("kal", 470, 650, 1.5, 1, sit=True, coat="#e8e4da", trousers="#e8e4da") * 0 + P("gal", 1280, 880, 1.7, -1, arm=[(30, 60), (60, 70)]) + P("kal", 520, 640, 1.2, 1, coat="#e8e4da", hair="#2a1e18")
    return b


def m12b_shell():
    b = sky("night", 500, 8) + shells(8, 2, 40, 300) + night_ground(500) + path("M0 900 L640 640 L960 640 L1600 900 Z", "#3a2e22")
    b += "".join(silhouette(300 + k * 110, 700 + (k % 3) * 36, 1.0, 1, "#0a0a12") for k in range(8)) + g(glow(0, 0, 160, "#ffb050", .9) + circ(0, 0, 14, "#ffe8b0") + path("M0 0 C-60 -100 -140 -200 -240 -280", "none", "#ffc070", 5, op(.8)), 880, 560, 1.0)
    b += lying(1250, 880, 1.2, -1, "#4a4a42", False) + P("pest", 560, 880, 1.5, 1, tilt=-18)
    return b


def m12c_dying():
    b = sky("night", 520, 9) + flashes(9, 3, 380, 520, "#ff8030", 200, 1400, 1.2) + night_ground(520) + path("M0 900 L500 640 L1100 640 L1600 900 Z", "#2a2218")
    b += lying(780, 840, 1.9, 1, "#3a3a34", False) + line(1000, 836, 1180, 826, "#9a9aa0", 6) + "".join(g(rect(-24, -170, 18, 170, "#0a0a12") + rect(6, -170, 18, 170, "#0a0a12"), 200 + k * 330, 700, 1.0) for k in range(5))
    b += glow(1300, 560, 380, "#ff7030", .3)
    return b


def m13a_stretcher():
    b = sky("night", 480, 10) + hills_far(480, ("#1a2038", "#141a2e"), 4) + night_ground(480) + path("M0 760 C600 700 1000 640 1600 620 L1600 900 L0 900 Z", "#3a2e22")
    b += lying(760, 820, 1.8, 1, "#5a594a", True) + P("vol", 1040, 880, 1.2, -1, sit=False) * 0 + silhouette(1140, 840, 1.2, -1, "#0a0a12") + silhouette(260, 840, 1.2, 1, "#0a0a12") + lantern(500, 840, 1.0)
    return b


def m13b_turning_back():
    b = trench("night", 5, False) + lantern(800, 700, 1.4) + P("mikh", 520, 880, 1.8, 1, coat="#5a594a", arm=[(30, 50), (60, 40)]) + bandage(520, 880, 1.8, 1) + P("off", 1060, 880, 1.7, -1, coat="#4a5a46", hair="#d8c488") + P("boy", 1300, 880, 1.1, -1)
    return b


def m13c_going_back():
    b = trench("night", 6, True) + g(lying(0, 0, 1.3, 1, "#8a8a82", False), 1100, 830, 1.0) + P("mikh", 560, 880, 1.7, 1, tilt=18, arm=[(40, 90), (60, 120)]) + bandage(560, 880, 1.7, 1, hy=-302) * 0
    return b


def m14a_dawn():
    b = sky("dawn", 540, 2) + sea(540, 600, ("#6c7aa0", "#2a3558"), 4, .3) + hills_far(560, ("#4a5a6a", "#3a4a58"), 5) + vgrad(0, 600, W, 300, "#4a5a3a", "#2a3a22")
    b += "".join(ell(200 + k * 300, 580, 260, 28, "#e8d8d0", op(.35)) for k in range(5)) + glow(520, 560, 460, "#ffb070", .5)
    b += "".join(silhouette(100 + k * 90 + (k % 3) * 50, 720 + (k % 4) * 38, .5 + (k % 4) * .08, 1 if k % 2 else -1, "#1a1a22", False) for k in range(14))
    return b


def m15a_boulevard():
    b = boulevard("evening", 11, True, True) + P("mikh", 330, 870, 1.7, 1, coat="#5a594a") * 0 + P("kal", 640, 860, 1.5, 1) + P("gal", 840, 860, 1.5, 1) + P("prask", 1040, 860, 1.5, 1) + P("wom", 1260, 860, 1.4, -1, dress="#6a7aa8") + P("off", 1450, 860, 1.4, -1)
    return b


def m15b_mikhailov_alone():
    b = boulevard("dusk", 12, True, False) + g(rect(-60, -100, 120, 100, "#8a8478") + rect(-40, -260, 80, 160, "#a09a8c") + path("M-50 -260 L0 -320 L50 -260 Z", "#8a8478"), 1180, 620, 1.2)
    b += P("mikh", 760, 880, 1.8, 1, sit=False, arm=[(20, 70), (50, 60)]) + bandage(760, 880, 1.8, 1) + P("kal", 160, 780, 1.1, 1) + P("wom", 380, 780, 1.05, 1, dress="#b8606a") + bench(920, 760, 340)
    return b


def m15c_pests_tale():
    b = boulevard("dusk", 13, False, True) + P("pest", 640, 880, 1.7, 1, arm=[(40, 70), (80, 40)]) + P("off", 960, 870, 1.5, -1) + P("prask", 1130, 870, 1.5, -1) + P("wom", 1330, 870, 1.4, -1, dress="#6a5a8a")
    b += stretcher(1480, 640, .5, -1) * 0 + silhouette(300, 700, .6, 1) + silhouette(380, 700, .6, 1)
    return b


def m16a_exchange():
    b = field_valley("day", 14, True) + P("off", 520, 880, 1.7, 1, arm=[(40, 60), (70, 50)]) + P("zouave", 920, 880, 1.7, -1, arm=[(40, 60), (70, 50)]) + g(rect(-20, -34, 40, 34, "#6a4a30", 5) + line(-20, -26, 20, -26, "#e8c050", 3), 730, 740, 1.0)
    b += P("sold", 1220, 860, 1.3, -1) + P("fr", 1380, 860, 1.3, -1) + P("sold", 180, 860, 1.3, 1)
    return b


def m16b_soldiers_talk():
    b = field_valley("day", 15, True) + P("sold", 360, 880, 1.7, 1, coat="#c85a60") + P("zouave", 700, 880, 1.7, -1, arm=[(30, 60), (60, 40)]) + P("sold", 960, 880, 1.7, 1) + P("zouave", 1260, 880, 1.7, -1) + P("fr", 1480, 860, 1.3, -1) + P("off", 190, 860, 1.3, 1)
    return b


def m16c_boy():
    b = field_valley("overcast", 16, False) + P("boy", 700, 880, 2.1, 1) + g("".join(ell(k * 8 - 20, -10 - (k % 3) * 6, 9, 14, "#6a8ad8") + line(k * 8 - 20, -4, k * 8 - 20, 20, "#3a6a2c", 3) for k in range(6)), 760, 640, 1.6) + "".join(lying(900 + k * 150, 850 - (k % 2) * 20, .9, 1, "#5a5a50", False) * 1 for k in range(0)) + silhouette(1100, 780, .8, -1, "#3a3a44", False) + silhouette(1260, 790, .8, -1, "#3a3a44", False)
    return b


def m16d_reflection():
    b = bay("sunset", 470, True, 6) + shore(720, "#5a5a46") + g(ell(0, 0, 160, 50, "#4a4238") + ell(0, -26, 120, 36, "#5a5246"), 520, 800, 1.2) + flag(1240, 720, 1.2) + P("civ", 520, 760, 1.5, 1, sit=False)
    return b


# ---------------------------------------------------------------- August: 1-8
def a01a_dusty_road():
    b = valley_road("noon", 2) + cart(800, 700, 1.7, 1, True) + P("nik", 640, 640, 1.0, 1, sit=True, coat="#6a5e4c") * 0 + g(P("koz", 0, 0, 1.0, 1, sit=True, arm=[(20, 70), (40, 60)]) + bandage(0, 0, 1.0, 1), 840, 640, 1.0) + g(P("nik", 0, 0, 1.0, 1, sit=True), 1010, 640, .9)
    b += horse(1280, 700, .9, 1, "#6a4a30") * 0
    return b


def a01b_wounded_cart():
    b = valley_road("noon", 3) + cart(1040, 720, 1.5, -1, True) + g(P("koz", 0, 0, 1.0, 1, sit=True), 380, 700, 1.0) + P("sold", 840, 760, 1.2, 1) + bandage(840, 760, 1.2, 1) + g(lying(0, 0, 1.0, 1), 1040, 640, 1.2)
    return b


def a01c_lieutenant_thinking():
    b = valley_road("noon", 4) + cart(700, 760, 2.0, 1, True) + g(P("koz", 0, 0, 1.0, 1, sit=True, tilt=8), 740, 660, 1.2) + g(P("nik", 0, 0, 1.0, 1, sit=True), 1010, 660, 1.1) + ell(700, 790, 360, 40, "#e4d3a6", op(.4))
    return b


def a02a_melon_soldiers():
    b = sky("noon", 400, 5) + clouds(5, 4, 60, 220) + vgrad(0, 400, W, 500, "#b6a276", "#7a6a48") + rect(0, 380, 560, 220, "#cdbf9c") + path("M0 380 l60 -40 l70 30 l60 -34 l80 30 l90 -28 l200 40 Z", "#8a7a5c") + tufts(5, 640, 900, 40, "#6a7a44")
    b += g(ell(0, -22, 36, 30, "#5a8a3a") + path("M-30 -26 Q0 -50 30 -26", "none", "#3a5a2a", 4), 700, 800, 1.3) + P("sold", 520, 760, 1.5, 1, sit=True, arm=[(40, 60), (80, 60)]) + P("sold", 1000, 760, 1.5, -1, sit=True) + P("sold", 1260, 870, 1.5, -1) + cart(260, 640, .7, 1, True)
    return b


def a03a_station_porch():
    b = sky("noon", 420, 6) + vgrad(0, 420, W, 480, "#b6a276", "#8a7a56") + rect(240, 200, 1100, 420, "#d8cba4") + rect(240, 180, 1100, 28, "#8a5a44") + path("M220 200 L790 110 L1360 200 Z", "#7a5a44") + rect(700, 330, 160, 290, "#4a3220") + rect(320, 300, 150, 130, "#5a6a88") + rect(1020, 300, 150, 130, "#5a6a88") + rect(560, 610, 480, 22, "#8a7a64")
    b += P("civ", 660, 880, 1.7, 1, coat="#5a4a3a", arm=[(30, 40), (60, 20)]) + P("off", 1000, 880, 1.6, -1, arm=[(20, 70), (50, 60)]) + cup(980, 760, 1.2) * 0 + P("koz", 1260, 880, 1.6, -1)
    return b


def a03b_smoky_room():
    b = station_room(7) + smoke(7, 400, 400, 4, "#c8c0b0", .35, 1.8) + table2(800, 600, 560, 160, "#6a4a30") + samovar(680, 600, .9) + samovar(920, 600, .9) + cup(800, 596, 1.0) + bundle(220, 780, 1.4) + bundle(1420, 800, 1.3)
    b += P("koz", 440, 880, 1.7, 1, arm=[(20, 70), (40, 60)]) + P("off", 1160, 880, 1.7, -1, coat="#5a5a50") + g(lying(0, 0, 1.4, 1, "#6a6a5c", False), 1320, 880, 1.0)
    return b


def a04a_young_officers_tea():
    b = station_room(8) + table2(800, 590, 600, 170, "#6a4a30") + samovar(800, 590, .9) + cup(640, 586, 1.1) + cup(980, 586, 1.1) + glow(800, 380, 600, "#ffe0a0", .2)
    b += P("pest", 520, 880, 1.7, 1, coat="#7a6a58", arm=[(40, 60), (80, 40)]) + P("vol", 1100, 880, 1.65, -1) + P("koz", 1340, 880, 1.6, -1, coat="#5c5b4c", arm=[(30, 60), (60, 70)])
    return b


def a04b_money_worries():
    b = station_room(9) + bench(180, 760, 400) + P("pest", 560, 880, 1.8, 1, coat="#7a6a58") + P("koz", 960, 880, 1.8, -1, arm=[(20, 70), (40, 60)]) + note(780, 560, 1.4) * 0
    b += g(ell(0, 0, 50, 12, "#c8b070"), 780, 770, 1.0) * 0
    return b


def a05a_officer_from_p():
    b = station_room(10) + bundle(260, 800, 1.6) + P("civ", 620, 880, 1.8, 1, coat="#5a5a4a", hair="#8a6a40", arm=[(30, 40), (60, 20)]) + P("off", 1060, 880, 1.7, -1, coat="#5a5a50") + P("koz", 1300, 880, 1.6, -1)
    return b


def a05b_comfortable_life():
    b = room_bg("#a89870", "#988860", "#5a4030", False, 11, True, sky_t="overcast") + table2(780, 560, 520, 190, "#7a5a3a") + note(760, 548, 1.5) + lamp(980, 560, .8, "#c8603c")
    b += P("off", 560, 780, 1.7, 1, sit=True, seat="#5a3a24", arm=[(40, 70), (90, 70)]) + glow(1250, 300, 360, "#ffe0a0", .25)
    return b


def a06a_borscht_brothers():
    b = station_room(12) + table2(780, 600, 480, 170, "#6a4a30") + plate(780, 596, "#c0602c", 1.2) + P("wom", 1260, 880, 1.6, -1, dress="#7a5a4a", wide=1.2)
    b += P("koz", 500, 880, 1.7, 1, arm=[(30, 60), (70, 40)]) + P("vol", 880, 880, 1.55, -1, arm=[(30, 60), (60, 30)])
    return b


def a06b_porch_talk():
    b = sky("noon", 420, 13) + vgrad(0, 420, W, 480, "#b6a276", "#8a7a56") + rect(200, 120, 1200, 500, "#d8cba4") + rect(200, 100, 1200, 26, "#8a5a44") + rect(660, 260, 180, 360, "#4a3220") + rect(0, 620, W, 16, "#8a7a64") + rect(0, 650, W, 16, "#7a6a54") + rect(0, 680, W, 16, "#6a5a44")
    b += P("koz", 560, 700, 1.9, 1, arm=[(20, 70), (40, 60)]) + P("vol", 1000, 700, 1.7, -1, arm=[(30, 60), (60, 40)])
    return b


def a06c_young_volodya():
    b = sky("noon", 420, 14) + vgrad(0, 420, W, 480, "#b6a276", "#8a7a56") + rect(200, 120, 1200, 500, "#d8cba4") + rect(1000, 250, 140, 120, "#5a6a88") + rect(0, 640, W, 14, "#4a3220") + rect(0, 720, W, 14, "#4a3220")
    b += P("vol", 700, 760, 2.0, 1, coat="#cfc6b0", arm=[(30, 60), (70, 50)]) + P("koz", 1100, 760, 1.8, -1)
    return b


def a07a_brothers_silence():
    b = sky("evening", 420, 15) + vgrad(0, 420, W, 480, "#b0a074", "#7a6a48") + rect(200, 120, 1200, 500, "#d0c39c") + rect(660, 260, 180, 360, "#4a3220") + rect(0, 640, W, 14, "#8a7a64") + rect(0, 700, W, 16, "#7a6a54")
    b += P("koz", 620, 720, 1.9, 1) + P("vol", 1000, 720, 1.7, 1, tilt=8)
    return b


def a07b_counting_money():
    b = sky("evening", 420, 16) + vgrad(0, 420, W, 480, "#b0a074", "#7a6a48") + rect(200, 120, 1200, 500, "#d0c39c") + rect(660, 260, 180, 360, "#4a3220") + rect(0, 640, W, 14, "#8a7a64") + rect(0, 700, W, 16, "#7a6a54")
    b += P("koz", 640, 720, 1.9, 1, arm=[(30, 60), (70, 70)]) + P("vol", 1060, 720, 1.7, -1, tilt=8) + g("".join(rect(k * 8, -k * 4, 60, 28, "#e6dcb8", 2) for k in range(3)), 780, 520, 1.5)
    return b


def a08a_cart_to_sevastopol():
    b = valley_road("overcast", 17) + tree(260, 700, 520, "#3a2a1c", ("#4a6a3a", "#5a7a44", "#3f5a34"), 3) + tree(1400, 680, 540, "#3a2a1c", ("#4a6a3a", "#5a7a44", "#3f5a34"), 4) + cart(820, 780, 1.6, 1, True)
    b += g(P("koz", 0, 0, 1.0, 1, sit=True), 800, 700, 1.1) + g(P("vol", 0, 0, 1.0, 1, sit=True, tilt=6), 960, 700, 1.0)
    return b


def a08b_the_apology():
    b = valley_road("overcast", 18, False) + tree(260, 700, 520, "#3a2a1c", ("#4a6a3a", "#5a7a44", "#3f5a34"), 5) + cart(820, 800, 2.0, 1, True) + g(P("koz", 0, 0, 1.0, 1, sit=True, arm=[(40, 90), (70, 110)]), 760, 720, 1.4) + g(P("vol", 0, 0, 1.0, -1, sit=True, tilt=-10), 1060, 720, 1.2)
    return b


# ---------------------------------------------------------------- August: 9-17
def a09a_northern_hut():
    b = bay("evening", 430, True, 9) + shore(660, "#6a6a46") + smoke(9, 1000, 470, 5, "#e0dcd2", .5, 1.2) + g(path("M-170 0 L0 -140 L170 0 Z", "#5c7e3c") + rect(-150, 0, 300, 120, "#6a8a46") + rect(-34, 40, 68, 80, "#2a3a1c"), 1180, 760, 1.3)
    b += cart(300, 850, 1.3, 1, True) + P("koz", 640, 880, 1.6, 1) + P("vol", 900, 880, 1.5, 1, coat="#cfc6b0")
    return b


def a09b_porter_talk():
    b = hut_interior(9) + table2(800, 620, 520, 170, "#6a4a30") + bottle(720, 620, 1.2, "#3a2a1a") + bottle(860, 620, 1.2, "#3a2a1a") + cup(980, 616, 1.1)
    b += P("off", 500, 880, 1.8, 1, coat="#e8e4da", wide=1.35, arm=[(40, 60), (80, 50)]) + P("koz", 1120, 880, 1.7, -1) + P("vol", 1360, 760, 1.4, -1, sit=True) + bench(1200, 760, 260)
    return b


def a09c_commissary():
    b = hut_interior(10) + table2(780, 620, 520, 170, "#6a4a30") + g(rect(-40, -34, 80, 34, "#8a6a40", 4) + circ(0, -34, 8, "#c8a050"), 760, 620, 1.2) + glow(780, 440, 500, "#ffe0a0", .2)
    b += P("civ", 880, 880, 1.7, -1, coat="#4a6aa0", hair="#2a1e18", arm=[(30, 60), (60, 50)]) + P("koz", 440, 880, 1.7, 1) + P("vol", 1300, 880, 1.5, -1, sit=False)
    return b


def a10a_to_the_bridge():
    b = bay("night", 460, True, 10) + flashes(10, 3, 330, 460, "#ffb050", 0, 1600, .9) + shore(760, "#16161c") + rect(1000, 640, 600, 60, "#2a2018") + g(rect(0, -80, 120, 80, "#e8e2d0") * 0, 0, 0)
    b += P("sold", 1180, 880, 1.6, 1) + rifle(1210, 880, 1.6, 1) + P("koz", 560, 880, 1.7, 1) + P("vol", 800, 880, 1.55, 1) + lantern(1020, 880, 1.2)
    return b


def a10b_pontoon_bridge():
    b = sky("night", 440, 11) + sea(440, H, ("#0e1430", "#080a1c"), 11, .15) + shells(11, 3, 30, 300) + flashes(11, 3, 330, 440, "#ffb050", 0, 1600, 1.0)
    b += path("M-100 880 L1700 560 L1700 640 L-100 960 Z", "#4a3a2a") + path("M-100 880 L1700 560 L1700 580 L-100 900 Z", "#6a5a44") + "".join(line(100 + k * 160, 860 - k * 36, 100 + k * 160, 940 - k * 36, "#2a1e14", 6) for k in range(10))
    b += steamer(420, 540, .7, 1) + P("koz", 620, 840, 1.5, 1) + P("vol", 860, 810, 1.4, 1) + g(P("sold", 0, 0, 1.0, 1) + rifle(0, 0, 1.0, 1), 1160, 740, .9)
    return b


def a10c_the_adjutant_on_the_bridge():
    b = sky("night", 440, 12) + sea(440, H, ("#0e1430", "#080a1c"), 12, .15) + flashes(12, 3, 330, 440, "#ffb050", 0, 1600, 1.0) + path("M-100 920 L1700 600 L1700 680 L-100 1000 Z", "#4a3a2a")
    b += horse(520, 830, 1.5, 1, "#3a2a20") * 0 + g(horse(0, 0, 1.0, 1, "#3a2a20") + P("kal", 20, -120, 1.0, 1, sit=True, coat="#3a4a5e"), 520, 830, 1.5) + P("koz", 960, 860, 1.7, -1) + P("vol", 1230, 860, 1.5, -1, arm=[(10, 60), (30, 40)])
    return b


def a11a_dressing_station():
    b = hospital_hall(11, 2) + glow(800, 600, 700, "#ffcf80", .25) + P("sis", 600, 880, 1.7, 1) + P("sis", 800, 880, 1.7, 1) + P("koz", 1100, 880, 1.7, -1) + P("vol", 1320, 880, 1.5, -1)
    return b


def a11b_officers_ward():
    b = hospital_hall(12, 1) + cot(760, 820, 2.2, True, True, 1) + P("sis", 560, 880, 1.7, 1) + P("koz", 1100, 880, 1.7, -1) + P("vol", 1330, 880, 1.5, -1)
    return b


def a12a_street_at_night():
    b = street("night", False, 12, "#2a2630") + flashes(12, 3, 160, 380, "#ff9040", 200, 1400, 1.0) + P("vol", 700, 880, 1.7, 1) + P("nik", 1000, 880, 1.7, 1, coat="#6a5e4c") + bundle(1180, 880, 1.2)
    return b


def a12b_the_square():
    b = street("night", True, 13, "#2a2630") + flashes(13, 4, 150, 380, "#ff8030", 100, 1500, 1.1) + shells(13, 3, 30, 240) + P("wom", 360, 880, 1.6, 1, dress="#4a3a3a", tilt=8) + P("sail", 560, 880, 1.6, 1) + P("vol", 1180, 880, 1.6, -1, arm=[(10, 60), (30, 40)])
    return b


def a13a_commanders_room():
    b = room_bg("#6a5c44", "#5a4c36", "#3a2a1e", True, 6, False) + rect(220, 180, 160, 240, "#aab4b8", 4) + path("M240 200 L360 400", "none", "#2a2a30", 3) + table2(1000, 600, 520, 170, "#5a3e26") + candle(1000, 596, 1.5) + note(880, 586, 1.3) + glow(1000, 420, 560, "#ffc873", .3)
    b += bed2(300, 780, 1.1, 1, "#5a5a6a") * 0 + P("off", 600, 880, 1.8, 1, wide=1.3, arm=[(30, 60), (60, 70)]) + bandage(600, 880, 1.8, 1) + P("sold", 1360, 880, 1.7, -1, moust="#2a2018")
    return b


def a13b_the_lodging():
    b = log_shelter(13) + bed2(520, 780, 1.5, 1, "#a8545a") + lantern(1000, 700, 1.3) + P("vlang", 1000, 880, 1.7, -1) + P("nik", 1300, 880, 1.7, -1, coat="#6a5e4c") + P("vol", 280, 880, 1.6, 1)
    return b


def a14a_sleepless():
    b = room_bg("#4a4034", "#3a3228", "#2a1e16", True, 7, True) + shells(14, 2, 30, 100) * 0 + bed2(700, 780, 1.8, 1, "#5a5a4a") + glow(1230, 300, 300, "#ff9040", .15) + bundle(300, 860, 1.4)
    b += lying(700, 700, 1.5, 1, "#4a4a3a", False)
    return b


def a14b_the_prayer():
    b = room_bg("#4a4034", "#3a3228", "#2a1e16", True, 8, True) + bed2(900, 780, 1.8, -1, "#5a5a4a") + icon(440, 400, 1.2) + glow(440, 440, 400, "#ff9050", .3)
    b += P("vol", 640, 880, 1.8, -1, tilt=14, arm=[(40, 40), (50, 10)], arm2=[(30, 50), (50, 10)])
    return b


def a15a_to_the_fifth_bastion():
    b = sky("night", 440, 15) + shells(15, 4, 30, 300) + flashes(15, 4, 300, 440, "#ffa040", 0, 1600, 1.0) + night_ground(440) + path("M0 900 L560 520 L1040 520 L1600 900 Z", "#3a2e24") + earthwork(0, 700, 500, 60, "#2a2218") + earthwork(900, 1600, 500, 60, "#2a2218")
    b += P("koz", 760, 880, 1.8, 1) + P("sold", 1160, 700, 1.1, -1) + rifle(1190, 700, 1.1, -1) + lantern(300, 760, 1.2)
    return b


def a15b_the_blindage():
    b = room_bg("#7a5a44", "#6a4a38", "#8a6a44", True, 9, False) + icon(300, 400, 1.4) + table2(780, 620, 400, 150, "#6a4a30") + lamp(780, 620, .8, "#c8603c") + glow(780, 420, 560, "#ffc873", .3)
    b += P("off", 540, 880, 1.8, 1, coat="#e8e4da", wide=1.3, moust="#6a4a2c") + P("kal", 1060, 880, 1.6, -1) + P("koz", 1330, 880, 1.6, -1)
    return b


def a15c_after_the_audience():
    b = trench("night", 15, True) + P("koz", 640, 880, 1.8, 1, tilt=-4) + P("sail", 1140, 880, 1.7, -1) + g(rect(-60, -300, 120, 300, "#2a1c14") + rect(-50, -290, 100, 280, "#4a3220") + glow(0, -150, 200, "#ffc873", .5), 1400, 700, 1.0)
    return b


def a16a_company_blindage():
    b = log_shelter(16) + candle(800, 640, 1.8) + glow(800, 420, 760, "#ffc873", .35) + "".join(P("sold", 260 + k * 190, 880, 1.5, 1 if k < 3 else -1, sit=(k % 2 == 0)) for k in range(7)) + P("koz", 1400, 880, 1.7, -1)
    return b


def a16b_greeting_the_men():
    b = log_shelter(17) + candle(500, 620, 1.5) + glow(800, 420, 800, "#ffc873", .3) + P("koz", 520, 880, 1.9, 1, arm=[(30, 60), (70, 50)]) + P("sold", 880, 880, 1.65, -1) + P("sold", 1090, 880, 1.6, -1) + P("sold", 1290, 880, 1.6, -1) + P("boy", 1460, 880, 1.1, -1)
    return b


def a17a_card_game():
    b = vault(17) + "".join(g(rect(-60, -10, 120, 10, "#5a4a3a") + ell(0, 0, 130, 16, "#6a5a4a"), 800, 840, 1.0) for _ in range(1)) + cards(800, 800, 1.8) + bottle(640, 820, 1.4, "#3a2a1a") + bottle(960, 820, 1.4, "#3a2a1a") + candle(800, 770, 1.3) + glow(800, 560, 900, "#ffc873", .3)
    b += P("off", 380, 780, 1.4, 1, sit=True) + P("off", 1220, 780, 1.4, -1, sit=True, coat="#5a5a52") + P("off", 560, 560, 1.2, 1) * 0 + P("off", 800, 640, 1.0, 1) * 0 + P("koz", 1420, 880, 1.7, -1)
    return b


def a17b_the_quarrel():
    b = vault(18) + candle(800, 800, 1.2) + glow(800, 560, 900, "#ffc873", .3) + cards(800, 840, 1.3) + P("off", 500, 880, 1.9, 1, wide=1.3, hair="#c8c8c0", moust="#c8c8c0", arm=[(40, 20), (60, -20)]) + P("off", 1100, 880, 1.8, -1, coat="#5a5a52", arm=[(40, 60), (60, 30)]) + P("koz", 1380, 880, 1.7, -1) * 0
    return b


# ---------------------------------------------------------------- August: 18-27
def a18a_officers_room():
    b = room_bg("#8a7e60", "#7c7050", "#4a3426", False, 10, True) + table2(800, 600, 640, 180, "#6a4a30") + samovar(800, 600, .9) + cup(640, 596, 1.1) + cup(960, 596, 1.1)
    b += P("vol", 560, 880, 1.7, 1) + P("off", 1060, 880, 1.7, -1, coat="#5a5a52") + P("vlang", 1330, 880, 1.5, -1) + glow(800, 400, 500, "#ffe0a0", .2)
    return b


def a18b_kraut_arrives():
    b = room_bg("#8a7e60", "#7c7050", "#4a3426", False, 11, True) + table2(1000, 600, 500, 180, "#6a4a30") + cup(960, 596, 1.0) + P("kraut", 540, 880, 1.9, 1, arm=[(30, 60), (60, 40)]) + P("off", 1200, 880, 1.7, -1, hair="#b8502c", moust="#b8502c", beard=("#b8502c", 50)) + P("vol", 1440, 880, 1.5, -1)
    return b


def a19a_horses_and_profit():
    b = room_bg("#8a7e60", "#7c7050", "#4a3426", False, 12, True) + table2(780, 600, 620, 180, "#6a4a30") + note(780, 586, 1.3)
    b += P("kraut", 520, 880, 1.9, 1, arm=[(30, 60), (60, 20)]) + P("off", 1060, 880, 1.7, -1, hair="#b8502c", moust="#b8502c") + P("vol", 1320, 880, 1.5, -1) + P("vlang", 240, 880, 1.4, 1)
    return b


def a20a_colonels_dinner():
    b = room_bg("#6a5c44", "#5a4c36", "#3a2a1e", False, 13, True, sky_t="overcast") + smoke(13, 1230, 440, 3, "#9a9aa0", .5, 1.0) + table2(780, 600, 700, 170, "#6a4a30") + g(rect(-40, -50, 80, 50, "#d8d4c8", 10) + ell(0, -50, 40, 8, "#e8e4d8"), 780, 600, 1.4) + bottle(980, 600, 1.1, "#6a8aa0")
    b += P("off", 360, 880, 1.6, 1) + P("kraut", 600, 880, 1.7, 1) + P("vol", 1000, 880, 1.6, -1) + P("off", 1240, 880, 1.6, -1, coat="#5a5a52")
    return b


def a20b_the_lots():
    b = room_bg("#6a5c44", "#5a4c36", "#3a2a1e", True, 14, True) + table2(780, 600, 520, 170, "#6a4a30") + lamp(780, 600, .9, "#c8603c") + glow(780, 420, 640, "#ffc873", .3) + g(rect(-24, -30, 48, 30, "#4a4a42", 8), 880, 596, 1.1)
    b += P("vol", 560, 880, 1.8, 1, arm=[(20, 70), (40, 60)]) + P("kraut", 1060, 880, 1.7, -1) + P("off", 1300, 880, 1.6, -1) + P("vlang", 300, 880, 1.4, 1)
    return b


def a21a_setting_out():
    b = sky("sunset", 440, 15) + hills_far(440, ("#5a4a5a", "#4a3a4a"), 15) + vgrad(0, 440, W, 460, "#6a5a48", "#3a2e24") + rect(900, 260, 500, 360, "#b8a888") + rect(900, 240, 500, 24, "#6a4a3a") + smoke(15, 400, 440, 5, "#8a8090", .5, 1.4) + flashes(15, 2, 440, 500, "#ffa040", 100, 1500, .6)
    b += P("vol", 560, 880, 1.7, 1) + P("vlang", 800, 880, 1.5, 1) + "".join(silhouette(1000 + k * 100, 800 + (k % 3) * 24, 1.0, 1, "#1a1a22", False) for k in range(5))
    return b


def a21b_kornilov_battery():
    b = parapet_scene("dusk", 460, True, True, 1, 16, True, False, True) + P("vol", 460, 880, 1.8, 1) + P("sail", 1000, 880, 1.6, -1) + P("sail", 1200, 880, 1.6, -1) + g(path("M-100 0 L100 0", "none", "#00000000", 1) + ell(0, -40, 90, 24, "#14141c"), 1100, 860, 1.0)
    return b


def a22a_shelter_talk():
    b = log_shelter(22) + candle(900, 650, 1.6) + glow(800, 420, 760, "#ffc873", .35) + "".join(P("sold", 240 + k * 230, 880, 1.5, 1 if k < 3 else -1, sit=(k % 2 == 1)) for k in range(6)) + P("vol", 1440, 880, 1.7, -1)
    return b


def a22b_night_outside():
    b = sky("night", 520, 17) + shells(17, 5, 30, 360) + flashes(17, 3, 340, 520, "#ffa040", 0, 1600, 1.0) + night_ground(520) + earthwork(0, 1600, 520, 60, "#2a2218") + g(rect(0, -260, 160, 260, "#2a1e14") + rect(12, -250, 136, 250, "#14100c"), 1300, 760, 1.2)
    b += P("vol", 700, 880, 1.7, 1, sit=True, seat=None) + P("sold", 1000, 880, 1.7, -1, sit=True) + lantern(560, 880, 1.0)
    return b


def a23a_morning_trench():
    b = trench("dawn", 18, False) + P("sold", 540, 880, 1.7, 1, sit=True) + cross_small(700, 760, 1.4) + P("sold", 960, 880, 1.7, -1) + P("vol", 1280, 880, 1.6, -1)
    return b


def a23b_mortars_firing():
    b = parapet_scene("noon", 440, True, False, 0, 19, True, False, False) + g(path("M-40 0 L40 0 L30 -50 L-30 -50 Z", "#2a2a30") + rect(-18, -90, 36, 44, "#2a2a30") + smoke(1, 0, -90, 4, "#e4e0d8", .8, 1.0), 560, 760, 1.6) + g(path("M-40 0 L40 0 L30 -50 L-30 -50 Z", "#2a2a30") + rect(-18, -90, 36, 44, "#2a2a30"), 1080, 780, 1.4, -1)
    b += P("vol", 820, 880, 1.8, 1, coat="#e0dacb", arm=[(30, 60), (70, 40)]) + P("sold", 300, 880, 1.5, 1) + P("sold", 1380, 880, 1.5, -1)
    return b


def a24a_telegraph_hill():
    b = bay("noon", 430, True, 20) + hill(560, "#7a6a48", 20, 30) + vgrad(0, 600, W, 300, "#6a5a3c", "#3a2e1e") + smoke(20, 1020, 460, 5, "#f0eee8", .7, 1.0) + smoke(21, 1220, 470, 4, "#f0eee8", .6, 1.0) + horse(1180, 840, 1.3, -1, "#5a3a24")
    b += P("nav", 520, 880, 1.8, 1, arm=[(40, 50), (90, 20)]) + g(rect(0, -10, 90, 10, "#3a2a1c") + rect(80, -18, 20, 18, "#c8a050"), 620, 650, 1.0) * 0
    return b


def a24b_assault_seen():
    b = bay("smoky", 430, True, 21) + hill(560, "#7a6a48", 21, 30) + vgrad(0, 600, W, 300, "#6a5a3c", "#3a2e1e") + smoke(22, 980, 460, 6, "#8a6a9a", .65, 1.2) + "".join(silhouette(860 + k * 38, 500 + (k % 2) * 6, .18, 1, "#1a1a28", False) for k in range(14))
    b += P("nav", 520, 880, 1.8, 1, arm=[(40, 50), (90, 20)]) + horse(1200, 860, 1.4, -1, "#5a3a24")
    return b


def a25a_the_run_to_the_company():
    b = parapet_scene("dawn", 460, True, True, 0, 22, True, False, False) + smoke(22, 700, 600, 6, "#aaa6b0", .6, 1.6)
    b += P("koz", 680, 880, 1.9, 1, tilt=-6, arm=[(40, 20), (90, -40)]) + line(790, 600, 880, 520, "#c8ccd4", 5) + "".join(silhouette(160 + k * 120, 790 + (k % 3) * 26, 1.1, 1, "#14141c", True, True) for k in range(4)) + "".join(silhouette(1040 + k * 110, 770 + (k % 3) * 22, 1.0, -1, "#243a66", True, False) for k in range(4))
    return b


def a25b_stretcher_and_priest():
    b = sky("overcast", 440, 23) + vgrad(0, 440, W, 460, "#7a6a54", "#3a2e24") + rect(900, 240, 600, 360, "#d8d4c4") + rect(900, 220, 600, 26, "#6a4a3a") + rect(1100, 360, 120, 240, "#3a2a20")
    b += g(lying(0, 0, 1.0, 1, "#6a6a5c", True), 520, 800, 1.7) + P("doc", 900, 880, 1.7, 1, moust="#2a2018", beard=("#2a2018", 40)) + P("priest", 1280, 880, 1.8, -1) + P("sold", 180, 880, 1.5, 1)
    return b


def a26a_french_are_coming():
    b = parapet_scene("smoky", 460, True, True, 0, 24, True, False, False) + smoke(24, 400, 640, 6, "#b8b4b0", .7, 1.6) + g(path("M-40 0 L40 0 L30 -50 L-30 -50 Z", "#2a2a30") + rect(-18, -90, 36, 44, "#2a2a30"), 640, 790, 1.5) + g(path("M-40 0 L40 0 L30 -50 L-30 -50 Z", "#2a2a30") + rect(-18, -90, 36, 44, "#2a2a30"), 1000, 800, 1.5)
    b += P("vol", 820, 880, 1.8, 1, coat="#e0dacb", tilt=-8) + P("vlang", 560, 880, 1.4, -1) + "".join(silhouette(1160 + k * 80, 700 + (k % 2) * 26, .9, -1, "#243a66", True, True) for k in range(4))
    return b


def a26b_surrounded():
    b = parapet_scene("smoky", 460, True, True, 0, 25, True, False, False) + smoke(25, 800, 600, 8, "#a8a4a8", .75, 1.8)
    b += P("vlang", 700, 880, 1.7, 1, arm=[(40, 20), (90, -60)]) + line(840, 700, 960, 520, "#4a4a52", 10) + "".join(silhouette(1000 + k * 90, 760 + (k % 3) * 20, 1.1, -1, "#243a66", False, True) for k in range(4)) + "".join(silhouette(1010 + k * 110, 700 + (k % 2) * 40, 1.0, -1, "#6a2a2a", False, False) * 0 for k in range(1))
    return b


def a27a_steamer_crossing():
    b = sky("night", 480, 27) + sea(480, H, ("#0e1430", "#080a1c"), 27, .15) + flashes(27, 3, 380, 500, "#ff5020", 0, 600, 1.4) + glow(200, 480, 520, "#ff6a30", .5) + smoke(27, 300, 470, 5, "#3a3a48", .6, 1.4) + deck(640)
    b += rect(60, 560, 1480, 24, "#4a3a2a") + "".join(line(60 + k * 120, 560, 60 + k * 120, 640, "#3a2a1c", 8) for k in range(13)) + "".join(P("sold", 240 + k * 190, 880, 1.4, 1 if k % 2 else -1, sit=(k % 3 == 0)) for k in range(7)) + P("vlang", 1380, 880, 1.7, -1, tilt=8) + horse(900, 820, 1.0, 1, "#3a2a20")
    return b


def a27b_empty_bastions():
    b = sky("night", 500, 28) + flashes(28, 4, 360, 520, "#ff5020", 0, 1600, 1.6) + glow(800, 520, 900, "#ff6a30", .35) + smoke(28, 400, 520, 7, "#3a3a48", .65, 1.8) + smoke(29, 1200, 520, 7, "#3a3a48", .65, 1.8) + night_ground(500)
    b += path("M0 900 L400 620 L1200 620 L1600 900 Z", "#2a2218") + g(ell(0, -22, 80, 24, "#14100c") + circ(-40, -40, 22, "#14100c") + circ(46, -40, 22, "#14100c"), 420, 780, 1.4) + g(ell(0, -30, 70, 22, "#14100c") + line(-60, -30, 60, -90, "#14100c", 12), 1150, 800, 1.4) + g(circ(0, -30, 36, "#14100c") + line(-36, -30, 36, -30, "#2a2218", 6), 800, 840, 1.6)
    return b


def a27c_the_bridge():
    b = sky("night", 440, 29) + sea(440, H, ("#0e1430", "#080a1c"), 29, .15) + flashes(29, 3, 330, 440, "#ff5020", 0, 700, 1.4) + glow(240, 440, 520, "#ff6a30", .4) + path("M-100 900 L1700 590 L1700 670 L-100 980 Z", "#4a3a2a")
    b += "".join(silhouette(100 + k * 125, 840 - k * 20, 1.0 - k * .02, -1, "#0a0a12", True, False) for k in range(12)) + g(cart(0, 0, 1.0, -1, True), 1100, 720, .8) + g(horse(0, 0, 1.0, -1, "#14100c"), 1300, 700, .8) + P("koz", 1440, 760, 1.2, -1) * 0
    return b

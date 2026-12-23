#!/usr/bin/env python3
"""The illustrations of The Duel (Chekhov): art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures from duel_cast.py.
The Caucasian seaside town, the Yellow Cliff picnic, the storm and the duel at dawn are shown with restraint: small figures, no violence on the page.
Each picture is a setting (kind:light) + people + props; run in this folder, then render.py makes the PNGs."""
import math, os
import artlib
from artlib import *
from duel_cast import *

FL = {"shore": 830, "street": 850, "room": 870, "roomn": 870, "garden": 850, "road": 800, "meadow": 840, "hill": 840, "nightsea": 830, "storm": 830, "dawn": 840, "pier": 800, "boat": 760, "study": 870}


def setting(kind):
    k, _, light = kind.partition(":")
    light = light or "day"
    if k == "shore":
        return coast_sky(light) + path("M0 720 C400 690 900 740 1600 700 L1600 900 L0 900 Z", "#d8c8a0" if light != "night" else "#3a3a46") + waves(7, 560, 720, 30)
    if k == "street":
        b = coast_sky(light) + rect(0, 640, W, 260, "#b8a98a" if light == "day" else "#4a4038")
        for i, x in enumerate((120, 420, 760, 1150, 1480)):
            b += whitehouse(x, 650, 1.0 + .1 * (i % 2), lit=light in ("dusk", "night")) + cypress(x + 140, 650, 240)
        return b + line(0, 700, W, 700, "#00000030", 4)
    if k in ("room", "study"):
        b = wall("#c9b998" if light == "day" else "#6a5a48", "#00000012", "#7a5a3a", 660) + window(1080, 130, 320, 300, ("#8fb4d6", "#d9e4ea"), False, 5, "#7a8c6a")
        return b + (frame(200, 180, 150, 110, "#6a8a8a") if k == "study" else frame(240, 170, 120, 130)) + rect(0, 650, W, 12, "#00000030")
    if k == "roomn":
        return wall("#4a3a34", "#00000022", "#2a1c18", 660) + window(1080, 130, 320, 300, ("#0c1022", "#2a2f4c"), False, 5, "#10201a") + lamp_glow(800, 560, 700, .35)
    if k == "garden":
        b = coast_sky(light) + rect(0, 620, W, 280, "#5f7a48" if light == "day" else "#2a3a2a") + hill(640, "#4a6a3a", 9, 20)
        return b + tree(200, 700, 420, seed=3) + tree(1400, 700, 380, seed=4) + cypress(1000, 640, 300) + tufts(2, 700, 880, 14, "#3f5a34")
    if k == "road":
        return coast_sky(light) + path("M0 900 L0 660 C500 640 1000 700 1600 600 L1600 900 Z", "#b49a70") + path("M0 900 L0 780 C500 740 1000 780 1600 700 L1600 900 Z", "#9a8260") + cypress(180, 700, 280) + cypress(1500, 660, 260)
    if k == "meadow":
        return coast_sky(light) + rect(0, 600, W, 300, "#6a8a4a" if light == "day" else "#33472f") + hill(620, "#4a6a3a", 11, 30) + tree(250, 700, 440, seed=5) + tree(1350, 690, 420, seed=6) + tufts(4, 700, 880, 20, "#3f5a34")
    if k == "hill":
        return coast_sky(light) + hill(560, "#7a6a50", 13, 50) + path("M0 900 L0 700 C500 600 1000 760 1600 640 L1600 900 Z", "#8a7a5a") + cypress(300, 720, 300) + cypress(1250, 660, 280) + tufts(5, 740, 880, 14, "#5a6a3a")
    if k in ("nightsea", "boat"):
        return coast_sky("night") + stars(3) + circ(1280, 180, 54, "#f2e6cc") + waves(4, 560, 900, 55, "#9fb0d8", .45)
    if k == "storm":
        return coast_sky("storm") + waves(8, 560, 900, 60, "#cfd8e4", .5) + rain(9, 140, .35)
    if k == "dawn":
        return coast_sky("dawn") + rect(0, 600, W, 300, "#4a6a4a") + hill(620, "#385a40", 15, 26) + circ(1100, 560, 70, "#ffe2a0", op(.9)) + glow(1100, 560, 420, "#ffd080", .4) + tufts(6, 680, 880, 22, "#2f4a34")
    if k == "pier":
        return coast_sky(light) + waves(5, 560, 900, 36) + rect(0, 760, W, 40, "#5a4630") + "".join(rect(x, 800, 18, 100, "#3a2c20") for x in range(40, W, 160))
    raise KeyError(kind)


def prop(p):
    n, x, y = p[0], p[1], p[2]
    a = p[3:]
    if n == "table": return table(x, y, a[0] if a else 420)
    if n == "lamp": return lamp(x, y)
    if n == "candle": return candle(x, y)
    if n == "fire": return glow(x, y - 40, 300, "#ff9a3a", .6) + path(f"M{x} {y} C{x-40} {y-40} {x-10} {y-70} {x} {y-110} C{x+10} {y-70} {x+40} {y-40} {x} {y} Z", "#ffb23a") + ell(x, y + 4, 60, 12, "#2a1c14")
    if n == "carriage": return rect(x - 150, y - 150, 300, 90, "#2a2a32", 10) + path(f"M{x-170} {y-150} L{x+170} {y-150} L{x+140} {y-210} L{x-140} {y-210} Z", "#3a3a44") + circ(x - 100, y - 40, 44, "#1a1a20") + circ(x + 100, y - 40, 44, "#1a1a20") + horse(x + 330, y, .55, -1)
    if n == "boat": return path(f"M{x-170} {y-40} L{x+170} {y-40} Q{x+120} {y+30} {x-120} {y+30} Z", "#4a3220") + line(x, y - 40, x, y - 300, "#2a1c14", 8) + path(f"M{x+6} {y-290} L{x+150} {y-60} L{x+6} {y-60} Z", "#d9d2c0")
    if n == "hut": return rect(x - 120, y - 160, 240, 160, "#8a6a44") + path(f"M{x-140} {y-160} L{x} {y-230} L{x+140} {y-160} Z", "#5a4630") + rect(x - 24, y - 100, 48, 100, "#2a1c14")
    if n == "sofa": return rect(x - 150, y - 80, 300, 80, "#7a3a3a", 14) + rect(x - 160, y - 140, 320, 70, "#8a4a4a", 14)
    if n == "bed": return rect(x - 170, y - 70, 340, 70, "#e8e2d2", 10) + rect(x - 180, y - 120, 36, 120, "#5a3a24") + rect(x + 150, y - 100, 30, 100, "#5a3a24")
    if n == "desk": return rect(x - 200, y - 14, 400, 14, "#5a3a24") + rect(x - 180, y, 18, 110, "#4a2e1c") + rect(x + 164, y, 18, 110, "#4a2e1c")
    if n == "cloud": return ell(x, y, 260, 60, "#3a4050", op(.9)) + ell(x + 120, y + 20, 200, 50, "#2a3040", op(.9))
    if n == "flag": return line(x, y, x, y - 240, "#3a2c20", 7) + path(f"M{x} {y-240} L{x+120} {y-210} L{x} {y-170} Z", "#8a8a90")
    if n == "bush": return ell(x, y, 120, 70, "#3f5a34") + ell(x + 80, y + 10, 90, 55, "#4e6a3a")
    if n == "rocks": return ell(x, y, 160, 60, "#7a7468") + ell(x + 110, y - 20, 100, 50, "#8a847a")
    if n == "tavern": return rect(x - 150, y - 150, 300, 150, "#d8ccb0") + path(f"M{x-170} {y-148} L{x} {y-220} L{x+170} {y-148} Z", "#a8553a") + rect(x - 22, y - 90, 44, 90, "#4a3024")
    if n == "cart": return rect(x - 120, y - 80, 240, 40, "#5a4630") + circ(x - 70, y - 30, 40, "#2a1c14") + circ(x + 70, y - 30, 40, "#2a1c14") + line(x + 120, y - 60, x + 260, y - 90, "#3a2c20", 8)
    if n == "steamer": return path(f"M{x-220} {y} L{x+220} {y} L{x+170} {y+50} L{x-170} {y+50} Z", "#2a2a32") + rect(x - 80, y - 70, 160, 70, "#e8e4d8") + rect(x - 14, y - 130, 28, 60, "#a8333a") + glow(x, y - 20, 200, "#ffc873", .4)
    if n == "rain": return rain(x, y, .5)
    if n == "tent": return path(f"M{x-120} {y} L{x} {y-130} L{x+120} {y} Z", "#d8d0b8")
    if n == "boulder": return ell(x, y, 80, 50, "#6a6258")
    if n == "ledge": return path(f"M{x-300} {y} L{x+300} {y-40} L{x+300} 900 L{x-300} 900 Z", "#8a7452")
    if n == "street_lamp": return line(x, y, x, y - 240, "#2a2a32", 8) + rect(x - 18, y - 280, 36, 44, "#ffd27a") + glow(x, y - 260, 220, "#ffc873", .55)
    raise KeyError(n)


def P(fn, x, s=1.15, flip=1, y=None, **k): return (fn, x, s, flip, y, k)


def build(kind, people=(), props=(), over=""):
    b = setting(kind)
    fl = FL[kind.split(":")[0]]
    for p in props: b += prop(p)
    for fn, x, s, flip, y, k in people: b += fn(x, y or fl, s, flip, **k)
    return b + over


# ---------------------------------------------------------------- the scenes: name: (kind, people, props, alt text)
L, N, S, K, D, M = laevsky, nadya, samoylenko, koren, deacon, marya
SC = {
"01_bathing_shore": ("shore", [P(S, 520), P(L, 780, flip=-1), P(D, 1100, .7)], [("hut", 1350, 760)], "Morning on the town beach: the fat Dr Samoylenko and thin Laevsky stand at the water after bathing, a bathing hut and the bay behind them"),
"02_pavilion_morning": ("study", [P(S, 520), P(L, 900, flip=-1)], [("table", 700, 650, 360), ("lamp", 700, 650)], "In the doctor’s pavilion Samoylenko and Laevsky sit over a morning table, the sea in the window"),
"03_boudoir_iron": ("room", [P(L, 600), P(S, 1000, flip=-1)], [("sofa", 300, 860)], "Laevsky walks up and down in a stuffy room and complains of his life to the listening doctor"),
"06_dumbbells_and_horse": ("study", [P(S, 460, 1.2), P(L, 860, flip=-1)], [("desk", 1200, 760)], "Samoylenko, red and kindly, advises Laevsky, who shakes his head and gestures sharply"),
"04_northern_pines": ("shore:dusk", [P(L, 620, flip=-1), P(S, 960)], [], "At dusk on the shore Laevsky speaks of escaping north, to the pine woods and the mushrooms; the doctor listens"),
"05_letter_husband_dead": ("room:dusk", [P(L, 700), P(S, 1050, flip=-1)], [("candle", 860, 700)], "Laevsky confides in the doctor in a dim room, a candle burning between them"),
"07_boulevard_samoylenko": ("street", [P(S, 720, 1.0)], [("street_lamp", 1150, 760)], "Samoylenko walks home alone along the boulevard in the heat, white houses and cypresses around"),
"08_window_coffee": ("room", [P(L, 560), P(N, 1020, flip=-1, dress="#d8a0b8")], [("table", 800, 700, 300)], "Over morning coffee Laevsky watches Nadezhda Fyodorovna with growing irritation"),
"09_couch_flight_dream": ("room", [P(L, 820, sit=True, seat="#7a3a3a"), P(N, 1180, flip=-1)], [("sofa", 400, 870)], "Laevsky sits sunk in thought of flight while Nadezhda Fyodorovna stands near her bare-armed and uneasy"),
"10_clerk_papers": ("study:day", [P(L, 540), P(clerk, 1000, flip=-1)], [("desk", 800, 760)], "A clerk brings Laevsky papers to sign in his office, the sea bright in the window"),
"11_dinner_rice_soup": ("room", [P(L, 560, sit=True, seat="#5a3a24"), P(N, 1060, sit=True, flip=-1, seat="#5a3a24"), P(olga, 1400, flip=-1)], [("table", 810, 700, 420)], "Dinner for two at two o’clock: Laevsky and Nadezhda at a bare table, the maid Olga serving"),
"12_milk_jelly_hatred": ("room", [P(L, 560, sit=True, seat="#5a3a24"), P(N, 1060, sit=True, flip=-1, seat="#5a3a24")], [("table", 810, 700, 420)], "Laevsky loses patience at the table over the dishes; Nadezhda looks down"),
"13_samoylenko_drawing_room": ("room", [P(S, 700), P(clerk, 1100, flip=-1, coat="#4a3a2a")], [("sofa", 1300, 870)], "In the doctor’s drawing-room Samoylenko looks over his plans for the evening"),
"14_kitchen_orderly": ("room", [P(S, 520), P(officer, 960, flip=-1, coat="#7a7a82")], [("table", 1300, 740, 300)], "In the doctor’s hall the orderly Nikodim brings news while Samoylenko stands in his shirt"),
"15_dinner_table_soup": ("room:day", [P(K, 460, sit=True, seat="#5a3a24"), P(D, 1160, sit=True, flip=-1, seat="#5a3a24"), P(S, 820, 1.0)], [("table", 810, 700, 520)], "The hungry deacon and von Koren drum their heels under the table while Samoylenko brings the soup"),
"16_dinner_argument": ("room", [P(K, 460, sit=True, seat="#5a3a24"), P(D, 1160, sit=True, flip=-1, seat="#5a3a24"), P(S, 820, sit=True, seat="#5a3a24")], [("table", 810, 700, 520), ("lamp", 810, 640)], "At Samoylenko’s table von Koren speaks harshly of Laevsky, the doctor protesting and the deacon listening"),
"16b_chinese_scroll_fingers": ("room", [P(K, 560), P(S, 1000, flip=-1)], [], "Von Koren, with his sleeves rolled, explains his view of weak men to a protesting Samoylenko"),
"16c_failure_superfluous_man": ("room", [P(K, 520, 1.2), P(D, 1060, flip=-1)], [("table", 1300, 740, 300)], "Von Koren names Laevsky a failure and a superfluous man; the deacon stares at him"),
"16d_slippers_programme": ("room:dusk", [P(K, 560), P(D, 1000, flip=-1)], [("lamp", 1280, 760)], "Von Koren lays out his plans for the expedition while the lamp is lit"),
"17b_spiders_sarcoma": ("room:dusk", [P(K, 540), P(S, 1000, flip=-1)], [("candle", 1300, 760)], "Von Koren speaks of woman and the weak, Samoylenko shaking his head"),
"17c_koren_infectious_charlatan": ("room:dusk", [P(K, 560, 1.2), P(D, 1060, flip=-1)], [], "Von Koren calls Laevsky infectious like cholera and the deacon laughs and then stops"),
"17d_spencer_book_shoulder": ("room:dusk", [P(K, 560, 1.2), P(S, 1060, flip=-1)], [], "Von Koren leans toward Samoylenko over a book, the argument growing hotter"),
"18_dinner_quarrel": ("room:dusk", [P(S, 520), P(K, 940, flip=-1), P(D, 1320, .9, flip=-1)], [("lamp", 800, 760)], "The dinner quarrel: Samoylenko raises his hand and von Koren answers him coldly"),
"19_garden_tea_siesta": ("garden", [P(D, 600, sit=True, seat="#7a5a34"), P(K, 1100, flip=-1)], [("table", 800, 740, 300)], "Garden after dinner: the deacon dozes with his guitar, Koren with his tea under the trees"),
"22_shore_foreign_steamers": ("shore", [P(N, 640, 1.0, dress="#d8a0b8"), P(katya, 960, 1.0, flip=-1)], [("steamer", 1200, 600)], "Nadezhda Fyodorovna walks on the shore with a girl, a foreign steamer far out on the bay"),
"23_nadya_sea_whispers": ("shore", [P(N, 700, 1.1), P(M, 1000, flip=-1)], [], "Nadezhda Fyodorovna and Marya Konstantinovna whisper on the shore, the sea rippling behind"),
"24_bathing_hut": ("shore", [P(N, 560, 1.1), P(M, 880), P(katya, 1120, 1.0, flip=-1)], [("hut", 1380, 800)], "The ladies’ bathing hut on the beach; Nadezhda, Marya and Katya come out in their wraps"),
"25_sea_swim_kostya_nadya": ("shore", [P(kostya, 640, 1.0), P(katya, 840, 1.0)], [("boat", 1180, 640)], "Kostya and Katya paddle at the water’s edge, a small boat drawn up on the shingle"),
"27_bityugov_parlour": ("room", [P(M, 600), P(N, 1000, flip=-1)], [("sofa", 1280, 870)], "In Marya’s parlour the two women talk, the room untidy and hot"),
"28_carriages_south_road": ("road", [], [("carriage", 520, 780), ("carriage", 1120, 700)], "Two carriages drive along the dusty southern road in the sun, the sea blue below"),
"29_cliff_ledge_road": ("road", [], [("ledge", 800, 620), ("carriage", 900, 620)], "The carriage creeps along a ledge on the cliff road above the water; the ladies cry out"),
"30_black_yellow_dukhan": ("meadow", [P(kerbalay, 1000, 1.0)], [("tavern", 520, 780), ("flag", 1250, 780)], "At the tavern where the Black River meets the Yellow the dukhan keeper stands by his door"),
"31_meadow_drying_shed": ("meadow", [P(S, 520, 1.0), P(L, 820), P(N, 1120, 1.05, flip=-1)], [("cart", 1400, 800), ("tent", 220, 780)], "The party arrives in a green meadow by an old drying shed and spreads out"),
"32_kirilin_orders_wine": ("meadow:dusk", [P(kirilin, 700), P(achmianov, 1000, flip=-1)], [("table", 1300, 760, 300)], "Kirilin and young Achmianov sit with the wine at a log table; Kirilin gives orders"),
"33_nadya_on_the_hill_fire": ("hill:dusk", [P(N, 720, 1.1)], [("fire", 1100, 820)], "Nadezhda Fyodorovna stands on the hill by the fire in the evening, merry and playful"),
"34_deacon_vision_procession": ("hill:dusk", [P(D, 620, 1.1)], [("fire", 1000, 820), ("boulder", 1300, 830)], "The deacon at the fire looks at the people, the stones and the twilight, moved"),
"35_hill_path_kirilin": ("hill:dusk", [P(kirilin, 560, 1.1), P(achmianov, 1000, .95, flip=-1)], [("bush", 300, 850)], "Kirilin and Achmianov climb the mountain path in the dusk"),
"36_picnic_fish_soup": ("meadow:dusk", [P(S, 380, .95), P(K, 720, .95), P(D, 1060, .95), P(L, 1380, .95, flip=-1)], [("fire", 850, 830)], "Down below the fish soup is ladled out and the picnickers eat in the twilight"),
"37_carriages_homeward": ("road:night", [], [("carriage", 520, 790), ("carriage", 1150, 730)], "Late at night the carriages drive home along the dark road"),
"38_koren_carriage_macaques": ("road:night", [P(K, 600, 1.1), P(D, 1000, flip=-1)], [("carriage", 1300, 800)], "In the night carriage von Koren speaks of the macaques; the deacon listens in silence"),
"39_letter_candle": ("roomn", [P(L, 640), P(N, 1050, flip=-1)], [("candle", 820, 740)], "Back home in the dark room Laevsky and Nadezhda face each other over a letter and a candle"),
"40_street_steamer_lights": ("street:night", [P(L, 740, 1.0)], [("street_lamp", 1180, 800), ("steamer", 1450, 620)], "Laevsky walks the night street, the lights of a steamer out on the bay"),
"41_samoylenko_nightcap_window": ("roomn", [P(S, 660, 1.2, coat="#e8e2d2")], [("lamp", 1000, 780)], "Samoylenko in his nightcap at the window in lamp-light, woken by a knock"),
"42_wine_peaches_table": ("roomn", [P(S, 560, sit=True, seat="#5a3a24"), P(L, 1060, sit=True, flip=-1, seat="#5a3a24")], [("table", 810, 700, 380), ("lamp", 810, 640)], "At night Samoylenko and Laevsky sit at the table with wine and peaches"),
"43_koren_desert_vision": ("roomn", [P(L, 560, 1.2), P(S, 1060, flip=-1)], [("candle", 820, 740)], "Laevsky speaks about von Koren and his despotic nature while Samoylenko listens by candle"),
"43b_naples_sea_poor_fauna": ("roomn", [P(L, 700, 1.2), P(S, 1100, sit=True, flip=-1, seat="#5a3a24")], [("lamp", 1300, 780)], "Laevsky paces, speaking of Naples and the sea, the doctor seated"),
"43c_despots_flies_picture": ("roomn", [P(L, 600, 1.2), P(S, 1050, flip=-1)], [("lamp", 1300, 780)], "Laevsky argues that despots’ ideals kill like flies, the doctor deep in thought"),
"44_marya_arrives_hands": ("room", [P(M, 620), P(N, 1050, flip=-1, dress="#d8a0b8")], [("sofa", 1300, 870)], "Marya Konstantinovna arrives unexpectedly and takes Nadezhda’s hands"),
"45_marya_sofa_confession": ("room", [P(M, 800, sit=True, seat="#7a3a3a"), P(N, 1150, sit=True, flip=-1, seat="#7a3a3a")], [], "On the sofa Nadezhda Fyodorovna confesses to Marya, who listens with pity"),
"46_marya_untidy_house": ("room", [P(M, 560), P(N, 1000, flip=-1)], [("table", 1300, 740, 280)], "Marya speaks sharply of the untidy house while Nadezhda bows her head"),
"47_nadya_fever_bed": ("roomn", [P(N, 560, 1.1), P(M, 1100, flip=-1)], [("bed", 800, 860), ("candle", 1300, 780)], "Nadezhda lies feverish in bed and Marya bends over her to kiss her forehead"),
"49_doctor_parade_hall": ("room", [P(S, 700, 1.15, coat="#e8e2d2"), P(clerk, 1100, flip=-1)], [], "The next morning Samoylenko in gala dress goes through the hall"),
"50_koren_study_samoylenko": ("study", [P(K, 520, 1.2), P(S, 1000, flip=-1)], [("desk", 800, 760)], "Samoylenko visits von Koren in his study, the zoologist with his maps and instruments"),
"51_hundred_rouble_note": ("study", [P(K, 560), P(S, 1020, flip=-1)], [("desk", 800, 760)], "At the desk Samoylenko holds up a hundred-rouble note to von Koren"),
"51b_koren_faces_samoylenko": ("study", [P(K, 620, 1.2), P(S, 1000, flip=-1)], [], "Von Koren draws close to the doctor and looks him in the eyes"),
"52_bishop_on_horseback": ("road", [P(K, 600, 1.0)], [("rocks", 300, 860)], "Von Koren tells how the bishop travels his diocese on horseback"),
"54_birthday_drawing_room": ("room", [P(M, 540), P(katya, 880, 1.0), P(kostya, 1100, 1.0, flip=-1)], [("table", 1250, 760, 340)], "Kostya’s birthday: Marya’s drawing-room with children and a cake"),
"55_study_friday": ("study", [P(S, 600), P(L, 1050, flip=-1)], [("desk", 820, 760)], "Samoylenko and Laevsky in the study on a Thursday, the guests expected"),
"56_post_game_table": ("room", [P(L, 420, sit=True, seat="#5a3a24"), P(K, 820, sit=True, seat="#5a3a24"), P(kirilin, 1200, sit=True, flip=-1, seat="#5a3a24")], [("table", 820, 700, 540), ("lamp", 820, 640)], "At the post game table the men play cards while the ladies talk"),
"57_nadya_notes_necktie": ("room", [P(N, 800, 1.1)], [("table", 1100, 740, 300)], "Nadezhda reads the little note, her face frightened, and ties a necktie"),
"58_notes_hysterics": ("roomn", [P(L, 560), P(N, 1050, flip=-1)], [("candle", 820, 740)], "Laevsky holds two notes while Nadezhda breaks into tears"),
"59_phosphorescent_sea": ("nightsea", [P(L, 700, 1.1), P(N, 960, 1.05, flip=-1)], [("rocks", 1300, 860)], "By the phosphorescent sea at night Laevsky and Nadezhda walk along the shore"),
"60_boulevard_three_walking": ("street:night", [P(L, 520), P(N, 800), P(achmianov, 1080)], [("street_lamp", 1350, 800)], "Three walk the boulevard under lamps: Laevsky, Nadezhda and young Achmianov"),
"61_lane_to_muridov": ("street:night", [P(N, 800, 1.1)], [("street_lamp", 1100, 800)], "Nadezhda goes along a dark lane toward Muridov’s house"),
"62_achmianov_bench_waits": ("nightsea", [P(achmianov, 840, 1.1, sit=True, seat="#5a4630")], [("street_lamp", 1250, 840)], "Achmianov waits on a bench above the dark sea"),
"64_laevsky_walks_to_doctor": ("street", [P(L, 800, 1.1)], [("street_lamp", 1250, 860)], "Laevsky walks through the sunlit street to the doctor’s house"),
"65_drawing_room_album": ("room", [P(K, 520), P(S, 1000, flip=-1)], [("table", 1300, 740, 280)], "Laevsky meets von Koren in the doctor’s drawing-room, an album open on the table"),
"66_samoylenko_enters_sweating": ("room", [P(S, 600, 1.2), P(K, 1050, flip=-1)], [], "Samoylenko enters without his coat, sweaty and crimson from the heat"),
"67_koren_accepts_challenge": ("room", [P(K, 560, 1.2), P(L, 1060, flip=-1)], [("table", 820, 740, 300)], "Von Koren accepts the challenge coldly; Laevsky stands white"),
"68_pavilion_cold_brandy": ("roomn", [P(L, 800, 1.2)], [("table", 1100, 740, 280), ("candle", 1100, 680)], "Laevsky alone in the pavilion over cold brandy"),
"69_sheshkovsky_cards_dinner": ("room", [P(sheshkovsky, 560), P(L, 1050, flip=-1)], [("table", 820, 740, 340)], "Laevsky asks Sheshkovsky to act as his second at the card table"),
"70_achmianov_meets_laevsky": ("street", [P(L, 600), P(achmianov, 1000, flip=-1)], [], "Near his lodging Laevsky meets breathless Achmianov"),
"71_muridov_back_door_candle": ("street:night", [P(L, 560), P(achmianov, 920)], [("candle", 1300, 800)], "Laevsky and Achmianov pass through a narrow lane to a back door with a candle"),
"73_seafront_before_storm": ("shore:dusk", [P(K, 600, 1.0), P(D, 1000, flip=-1), P(S, 1250, flip=-1)], [("cloud", 1200, 180)], "On the embankment before the storm von Koren, the deacon and Samoylenko talk as clouds gather"),
"73b_bees_and_drones": ("shore:dusk", [P(K, 700), P(D, 1100, flip=-1)], [("cloud", 1200, 180)], "Von Koren speaks of bees and drones; the deacon listens under the darkening sky"),
"74_cloud_over_sea_talk": ("storm", [P(K, 700, 1.0), P(D, 1050, flip=-1)], [("cloud", 600, 160), ("cloud", 1200, 130)], "A cloud grows over the sea while von Koren and the deacon quarrel about reason and science"),
"75_samoylenko_lightning": ("storm", [P(S, 600, 1.0), P(D, 980, flip=-1)], [("cloud", 800, 150)], "The doctor appears on the embankment as the first lightning crosses the sky"),
"76_wind_dust_embankment": ("storm", [P(K, 700, 1.0)], [("cloud", 800, 150)], "The wind lifts the dust on the embankment and the sea turns dark"),
"77_laevsky_night_poem": ("roomn", [P(L, 800, sit=True, seat="#5a3a24")], [("desk", 800, 760), ("candle", 900, 700)], "Laevsky at his desk at night, a throng of heavy thoughts"),
"78_lightning_window_storm": ("storm", [P(L, 800, 1.2)], [("cloud", 800, 150)], "Lightning flashes in the three windows of the room, Laevsky standing in the glare"),
"79_laevsky_remorse_candle": ("roomn", [P(L, 800, 1.2)], [("candle", 1100, 780)], "Laevsky remembers, the candle burning down"),
"79b_fallen_star": ("nightsea", [P(L, 800, 1.2)], [], "Laevsky stands under a sky where a star has fallen, silent"),
"81_nadya_mummy_blanket": ("roomn", [P(N, 800, 1.1)], [("bed", 800, 860), ("candle", 1250, 780)], "Nadezhda lies wrapped to her head in a blanket, small and still in the night"),
"82_deacon_dark_road_sea": ("road:night", [P(D, 700, 1.0)], [("rain", 1, 0)], "The deacon with his thick knotty stick goes down the dark road in the rain, the sea beyond"),
"83_dukhan_wet_flag_cart": ("meadow:dawn", [], [("tavern", 520, 780), ("flag", 1000, 780), ("cart", 1300, 820), ("rain", 2, 0)], "The valley of the Yellow River in the wet, a dukhan, its flag and a cart"),
"84_drying_shed_deacon_thoughts": ("meadow:dawn", [P(D, 800, 1.0)], [("tent", 300, 800)], "The deacon waits by the old shed in the grey morning, deep in thought"),
"85_carriage_clearing_waiting": ("dawn", [P(D, 400, .9, flip=-1)], [("carriage", 1100, 830)], "A carriage arrives at the dawn clearing and the deacon hides to watch"),
"86_green_rays_sunrise": ("dawn", [P(D, 400, .8, flip=-1)], [], "For the first time the deacon sees green rays at sunrise over the clearing"),
"87_seconds_pace_clearing": ("dawn", [P(officer, 500, .75), P(sheshkovsky, 780, .75), P(ustimovich, 1050, .75, flip=-1)], [], "The seconds pace out the distance on the clearing in the first light"),
"88_sheshkovsky_pleads": ("dawn", [P(sheshkovsky, 600, 1.0), P(ustimovich, 1000, flip=-1)], [], "Sheshkovsky pleads with the seconds to stop it"),
"89_pistols_barrier_marked": ("dawn", [P(L, 380, .7), P(K, 1220, .7, flip=-1)], [], "Two small figures stand far apart across the clearing as the barrier is marked"),
"90_laevsky_raises_pistol": ("dawn", [P(L, 450, .7), P(K, 1160, .7, flip=-1)], [], "Laevsky lifts his arm in the grey light, far from von Koren"),
"91_koren_aims_deacon_cries": ("dawn", [P(K, 1160, .7, flip=-1), P(L, 450, .7), P(D, 800, .5, flip=-1)], [], "Von Koren turns toward Laevsky as the deacon cries from the corn"),
"93_koren_deacon_at_bridge": ("road:dawn", [P(K, 580, 1.0), P(D, 1000, flip=-1)], [], "Afterwards von Koren and the deacon meet by the little bridge"),
"94_dukhan_god_talk": ("meadow", [P(kerbalay, 700, 1.0), P(K, 1000, flip=-1)], [("tavern", 420, 790)], "At the dukhan Kerbalay serves tea as theology is talked"),
"95_ride_home_diamonds": ("road", [], [("carriage", 520, 780), ("carriage", 1100, 700)], "Laevsky rides home in the carriage, the world suddenly bright"),
"96_garden_embrace": ("garden", [P(L, 700, 1.1), P(N, 1000, 1.05, flip=-1)], [], "At home in the garden Laevsky and Nadezhda embrace"),
"97_rain_wind_waves": ("storm", [P(K, 800, .9)], [("steamer", 1200, 600)], "Rain, wind and waves on the day von Koren sails away"),
"99_laevsky_window_writing": ("study", [P(L, 800, sit=True, seat="#5a3a24")], [("desk", 800, 760)], "Laevsky writing at his window in the little house with three windows"),
"100_koren_farewell_room": ("room", [P(K, 540, 1.2), P(L, 1060, flip=-1)], [("table", 820, 740, 300)], "Von Koren comes to say goodbye to Laevsky"),
"101_pier_lamps_boatmen": ("pier:dusk", [P(K, 620, .9), P(boatman, 1000, .9, flip=-1), P(S, 1300, .9, flip=-1)], [("street_lamp", 300, 800)], "At the pier under lamps von Koren is rowed out by boatmen"),
"102_boat_in_dark_waves": ("boat", [], [("boat", 700, 700), ("rain", 3, 0)], "A small boat rounds the pier and vanishes into the dark waves"),
}
NAMES = {n: (lambda n=n: build(SC[n][0], SC[n][1], SC[n][2])) for n in SC}
ALT = {n: v[3] for n, v in SC.items()}


def cover(lang="en"):
    S = 3000
    b = vgrad(0, 0, S, 1900, "#26304f", "#9a6a7a", "#f0b078") + circ(1500, 1750, 160, "#ffe2a0") + glow(1500, 1750, 900, "#ffd080", .35)
    b += path("M0 1700 C500 1560 1000 1720 1500 1620 C2000 1520 2500 1700 3000 1600 L3000 1900 L0 1900 Z", "#40466a")
    b += rect(0, 1900, S, 1100, "#2f4a38") + vgrad(0, 1900, S, 1100, "#35523f", "#14241a")
    b += g(laevsky(0, 0, 1, 1, coat="#e4dfcf"), 560, 2760, 3.4) + g(koren(0, 0, 1, -1), 2440, 2760, 3.4)
    b += g(deacon(0, 0, 1, 1), 1500, 2250, 1.4)
    if lang == "ru":
        a, t, sub = "АНТОН ЧЕХОВ", [("Дуэль", 400)], ["ПОВЕСТЬ · 1891"]
    else:
        a, t, sub = "ANTON CHEKHOV", [("The Duel", 400)], ["A NOVELLA · 1891"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="260" font-size="110" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 640
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y+130+k*120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")

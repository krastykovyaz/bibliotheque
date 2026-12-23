#!/usr/bin/env python3
"""Puts the scene marks ("@picture") into tr/*.txt before the given paragraphs (part, paragraph). Run again after changing MARKS."""
import glob
MARKS = {("I", 1): "01_picture_shop", ("I", 3): "02_dealer_pitch", ("I", 7): "03_portrait_found", ("I", 17): "04_dusk_walk", ("I", 18): "05_studio_nikita",
         ("I", 33): "06_professor_warns", ("I", 34): "07_envy_rich_painter", ("I", 36): "08_face_in_moonlight", ("I", 37): "09_fear_corner", ("I", 38): "10_dream_old_man",
         ("I", 39): "11_dream_lips", ("I", 41): "12_night_window", ("I", 42): "13_morning_after", ("I", 44): "14_landlord_quarter", ("I", 55): "15_roll_falls",
         ("I", 65): "16_gold_table", ("I", 67): "17_tailor_spree", ("I", 68): "18_new_studio_newspaper", ("I", 70): "19_lady_arrives", ("I", 85): "20_lise_sitting",
         ("I", 92): "21_psyche_studio", ("I", 93): "22_ladies_see_psyche", ("I", 103): "23_busy_studio", ("I", 104): "24_society_dinner", ("I", 107): "25_praise_press",
         ("I", 108): "26_miser_chests", ("I", 109): "27_rome_hermit", ("I", 110): "28_academy_hall", ("I", 112): "29_fallen_angel", ("I", 114): "31_eyes_return", ("I", 115): "32_illness_portraits",
         ("II", 1): "33_auction_hall", ("II", 2): "34_auction_portrait", ("II", 4): "35_artist_b_speaks", ("II", 7): "36_kolomna_street", ("II", 8): "37_kolomna_rooms",
         ("II", 9): "38_moneylender_house", ("II", 10): "39_empress_court", ("II", 11): "40_wedding_beauty", ("II", 12): "41_pedestrian_dread",
         ("II", 13): "42_father_church_painting", ("II", 14): "43_moneylender_sits", ("II", 18): "45_rival_pupil_church",
         ("II", 19): "46_friend_fire", ("II", 26): "47_friend_tells", ("II", 32): "48_monk_wilderness", ("II", 33): "49_son_meets_father", ("II", 36): "50_father_confides",
         ("II", 40): "51_portrait_gone"}
MARKS = {k: f"{i:02d}_{v.split('_', 1)[1]}" for i, (k, v) in enumerate(MARKS.items(), 1)}
part, n = None, 0
for f in sorted(glob.glob("tr/*.txt")):
    out = []
    for l in open(f, encoding="utf-8").read().split("\n"):
        if l.startswith("@"):
            continue
        if l.startswith("== "):
            part, n = l[3:].strip(), 0
            out.append(l)
            continue
        if l.strip():
            n += 1
            if (part, n) in MARKS:
                out.append("@" + MARKS[(part, n)])
        out.append(l)
    open(f, "w", encoding="utf-8").write("\n".join(out))

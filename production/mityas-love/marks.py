#!/usr/bin/env python3
"""Rewrites the "@picture" marks in tr/*.txt from the table below (one mark before the given paragraph of a part). Run once after changing the table."""
import glob, re
M = """I 1 01_tverskoy_spring
I 11 01_tverskoy_spring
II 1 02_kislovka_room
II 2 02a_december_moscow
II 5 02_kislovka_room
III 1 03_exam_stage
III 6 02_kislovka_room
IV 1 04_corridor_veil
V 1 02_kislovka_room
V 7 05_packing_protasov
V 11 02_kislovka_room
VI 1 06a_cab_through_moscow
VI 2 06_station_platform
VII 1 07_train_dusk
VII 4 08_night_village_rain
VIII 1 09_estate_morning
VIII 4 10_parasha_floors
IX 1 09_estate_morning
IX 3 11_spring_ride
X 1 12_owl_night
X 4 13_coffin_lid_porch
XI 1 14_window_rooks
XII 1 15_letter_in_orchard
XIII 1 16_garden_bloom
XIII 8 17_library_journals
XIV 1 18_orchard_girls
XIV 9 16_garden_bloom
XIV 19 18_orchard_girls
XIV 25 18d_cuckoo_fir
XV 1 19_mirror_balcony
XV 9 19b_mothers_room
XV 16 20_evening_pacing
XVI 2 21_moon_night
XVI 5 22_spruce_avenue
XVII 1 23_balcony_headman
XVIII 3 24_morning_wallpaper
XVIII 4 22_spruce_avenue
XIX 2 25_racing_droshky
XIX 17 25c_belfry_evening
XX 1 16_garden_bloom
XX 4 26_orchard_alyonka
XX 24 26c_girls_lunch
XXI 1 28_church_path
XXII 1 29_balcony_telegram
XXIII 1 30_gallop_rye
XXIII 4 31_foresters_lodge
XXIV 1 31_foresters_lodge
XXIV 16 32_forest_evening
XXV 1 33_return_dusk
XXVI 1 24_morning_wallpaper
XXVI 4 35_empty_house_dusk
XXVII 1 36_dusk_garden_crescent
XXVII 3 36b_hut_moths
XXVII 7 36c_hut_antares
XXVIII 1 37_rain_garden
XXVIII 10 38_dark_room_rain
XXIX 1 39_night_window_rain"""
marks = {}
for l in M.split("\n"):
    p, n, a = l.split(); marks[(p, int(n))] = a
for f in sorted(glob.glob("tr/*.txt")):
    out, part, n = [], None, 0
    for line in open(f, encoding="utf-8").read().split("\n"):
        if line.startswith("@"):
            continue
        if line.startswith("== "):
            part, n = line[3:].strip(), 0; out.append(line); continue
        if line.strip():
            n += 1
            if (part, n) in marks:
                out.append("@" + marks.pop((part, n)))
        out.append(line)
    open(f, "w", encoding="utf-8").write("\n".join(out))
assert not marks, marks

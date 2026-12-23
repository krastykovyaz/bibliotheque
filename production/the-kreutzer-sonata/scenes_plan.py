#!/usr/bin/env python3
"""The picture plan: [part, paragraph, picture] (the picture starts at the first row of that paragraph). Writes scenes_plan.json."""
import json
PLAN = """
I 1 01_carriage_spring
I 7 02_station_tea
I 17 03_merchant_debate
I 29 04_merchant_lecture
I 47 05_merchant_leaves
II 1 06_debate_love
II 25 07_grey_man_laughs
II 40 08_pozdnyshev_tea
III 1 09_young_landowner
IV 1 10_schoolboy_night
IV 3 11_street_lamps
V 1 12_bachelor_rooms
V 8 13_mothers_matchmaking
VI 1 14_ball_dresses
VII 1 15_embankment
VIII 1 16_courtship_visit
IX 1 17_tea_in_bag
IX 5 18_shop_windows
X 1 19_boat_moon
XI 1 20_honeymoon_room
XI 6 21_night_carriage_talk
XI 15 22_carriage_outside_night
XII 1 23_dinner_two
XII 2 24_two_lamps
XIII 1 25_passengers_settle
XIII 6 26_dressing_mirror
XIII 9 27_priests_of_science
XIV 1 28_girls_schooled
XIV 4 29_cradle_nurse
XV 1 30_jealous_window
XV 9 31_empty_nursery
XVI 2 32_children_play
XVI 3 33_sickbed
XVI 4 34_nursery_quarrel
XVII 1 35_two_rooms
XVII 3 36_district_session
XVIII 1 37_moving_cart
XVIII 3 38_peasant_family
XIX 1 39_dawn_window
XIX 7 40_trukhachevsky_portrait
XX 1 41_quarrel_medal
XX 2 42_waiting_house
XX 8 43_door_bolt
XXI 1 44_trukhachevsky_arrives
XXI 3 45_first_duet
XXI 6 46_the_eyes
XXI 8 47_return_home
XXI 11 48_hall_leaving
XXII 1 49_sofa_cigarette
XXII 14 50_fury_shadows
XXIII 1 51_guests_gather
XXIII 5 52_kreutzer_playing
XXIII 7 53_music_waves
XXIV 1 54_farewell_wife
XXIV 3 55_faces_remembered
XXV 1 56_tarantass_road
XXV 3 57_old_man_grandson
XXV 5 58_railway_dread
XXVI 1 59_last_station
XXVI 10 61_corridor_hall
XXVI 12 62_nursery_night
XXVI 14 63_dark_study
XXVII 1 64_door_light
XXVII 9 65_shadows_on_wall
XXVII 13 66_dropped_violin
XXVII 19 67_locked_study
XXVIII 1 68_familiar_rooms
XXVIII 4 69_deathbed
XXVIII 12 70_coffin
XXVIII 17 71_dawn_station
"""
plan = [[l.split()[0], int(l.split()[1]), l.split()[2]] for l in PLAN.strip().split("\n")]
json.dump(plan, open("scenes_plan.json", "w"), indent=0)
print(len(plan), "scenes")

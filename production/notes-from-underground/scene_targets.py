#!/usr/bin/env python3
"""Scene plan: (minute of the EN audio at 150 words a minute, picture). snap() puts each on the nearest row start (a paragraph start wins within 0.6 min) and writes scenes_plan.json."""
import json, sys
T = [
 (0.0, "01_garret_fog"), (2.3, "02_petitioner"), (5.9, "03_empty_chairs"), (9.1, "04_insect_shadow"), (13.3, "05_shame_bed"), (17.6, "06_man_and_wall"),
 (20.3, "07_mouse_hole"), (22.8, "08_gentlemen_jeer"), (26.1, "09_twice_two"), (28.4, "10_toothache"), (32.9, "11_armchair_dust"), (35.8, "12_cobweb_laziness"),
 (39.8, "13_toast_to_picture"), (43.1, "14_golden_age_dream"), (45.7, "15_lecturer_tables"), (48.6, "16_cleopatra_pins"), (51.0, "17_conquerors"),
 (54.1, "18_gentleman_kicks_tables"), (57.3, "19_piano_key"), (61.2, "20_caprice_gingerbread"), (65.6, "21_colossus_motley"), (67.8, "22_free_will_signpost"),
 (71.1, "23_road_builder"), (74.4, "24_anthill"), (76.8, "25_laughing_on_ruins"), (79.0, "26_crystal_palace"), (82.3, "27_fig_in_pocket"),
 (84.0, "28_forty_years_cellar"), (87.5, "29_writing_desk"), (90.9, "30_yellow_snow_window"),
 (93.4, "31_snow_street_lamp"), (96.9, "32_office_colleagues"), (99.8, "32_office_colleagues"), (101.3, "33_broad_romantic"), (103.5, "33_broad_romantic"),
 (106.7, "34_night_reading"), (108.8, "35_tavern_billiards"), (111.5, "36_unsent_letter"), (114.6, "36_unsent_letter"), (116.8, "37_nevsky_prospect"),
 (121.0, "37_nevsky_prospect"), (123.0, "38_borrowing_antonych"), (125.3, "39_officer_steps_aside"), (126.9, "05_shame_bed"), (130.9, "40_dream_hero"),
 (133.7, "38_borrowing_antonych"), (136.1, "41_simonov_stairs"), (138.2, "42_simonov_room"), (141.6, "43_school_zverkov"), (144.2, "44_ferfichkin_trudolyubov"),
 (146.9, "42_simonov_room"), (150.8, "31_snow_street_lamp"), (153.5, "31_snow_street_lamp"), (157.1, "45_mirror_dressing"), (159.3, "45_mirror_dressing"),
 (162.1, "47_empty_private_room"), (164.0, "48_zverkov_enters"), (167.3, "49_dinner_table"), (170.3, "49_dinner_table"), (172.5, "49_dinner_table"),
 (175.7, "50_zverkov_toast"), (179.1, "51_pacing_the_wall"), (182.7, "51_pacing_the_wall"), (185.1, "52_night_cab"), (188.6, "52_night_cab"), (191.6, "52_night_cab"),
 (195.3, "53_brothel_hall_mirror"), (197.4, "54_dark_room_eyes"), (200.3, "55_liza_in_the_dark"), (203.3, "56_coffin_cellar"), (206.8, "55_liza_in_the_dark"),
 (210.2, "55_liza_in_the_dark"), (214.8, "55_liza_in_the_dark"), (218.5, "54_dark_room_eyes"), (223.1, "57_preaching_lamp"), (227.9, "58_hospital_ward"),
 (230.9, "58_hospital_ward"), (234.2, "59_grave_in_mud"), (238.3, "60_liza_sobbing"), (240.2, "61_liza_letter"), (243.4, "01_garret_fog"), (247.0, "62_letter_to_simonov"),
 (249.5, "63_waiting_for_liza"), (252.5, "63_waiting_for_liza"), (255.9, "64_daydream_redeemer"), (259.1, "65_apollon_portrait"), (262.3, "66_wages_standoff"),
 (265.4, "66_wages_standoff"), (269.8, "67_liza_in_the_doorway"), (272.3, "67_liza_in_the_doorway"), (275.9, "68_tea_silence"), (278.9, "69_the_tirade"), (281.6, "69_the_tirade"), (283.7, "70_embrace"),
 (288.1, "71_behind_the_screen"), (291.2, "72_note_on_table"), (294.4, "73_snowy_yard_run"), (296.8, "71_behind_the_screen"), (299.6, "30_yellow_snow_window"),
]
if __name__ == "__main__":
    rows = json.load(open("Notes_from_Underground_voice_script.json", encoding="utf-8"))
    import re
    W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
    cw, mins, first = 0, [], {}
    for r in rows:
        mins.append(cw / 150); cw += len(re.findall(W, r["text"]))
        first[r["id"]] = (r["paragraph"] == 1 or (r["part"], r["paragraph"]) != (rows[r["id"] - 2]["part"], rows[r["id"] - 2]["paragraph"]) if r["id"] > 1 else True)
    out, used = [], set()
    for m, art in T:
        best = min(range(len(rows)), key=lambda i: abs(mins[i] - m) - (0.6 if first[rows[i]["id"]] else 0))
        if best in used: print("DUP", m, art); continue
        used.add(best); r = rows[best]
        pc = sum(1 for x in rows[:best] if (x["part"], x["paragraph"]) == (r["part"], r["paragraph"]))
        out.append({"part": r["part"], "paragraph": r["paragraph"], "piece": pc, "art": art})
        if "-v" in sys.argv: print(f"{m:6.1f} -> {mins[best]:6.1f} {r['part']}.{r['paragraph']}.{pc} {art:28} {r['speaker'][:5]}: {r['text'][:70]}")
    out.sort(key=lambda s: [x["id"] for x in rows if (x["part"], x["paragraph"]) == (s["part"], s["paragraph"])][s["piece"]])
    json.dump(out, open("scenes_plan.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "scenes,", len({s["art"] for s in out}), "pictures")

#!/usr/bin/env python3
"""Puts the scene marks ("@picture" lines) into tr/*.txt: (part, paragraph) -> picture. Run once after the translation is final; build_inputs.py reads the marks."""
import glob, re
PLAN = {"I": [(1, "01_manor_dusk"), (7, "02_building_yard")], "II": [(1, "03_haymaking_glance")],
        "III": [(1, "04_forest_lodge"), (19, "05_ravine_nettles"), (26, "06_letter_desk"), (37, "06b_gardeners_hothouse")],
        "IV": [(1, "07_forest_thicket"), (7, "07b_broken_saplings"), (10, "07c_village_husband"), (18, "08_annensky_parlour")], "V": [(3, "09_liza_ball")],
        "VI": [(3, "10_mother_patience"), (13, "11_church_road")], "VII": [(1, "13_ledger_debts"), (4, "13b_wagonette_horse"), (7, "13c_liza_window")], "VIII": [(1, "14_terrace_coffee")],
        "IX": [(1, "15_house_cleaning"), (7, "15b_doorway_pail")], "X": [(1, "16_terrace_mothers")], "XI": [(1, "17_study_smoking"), (4, "18_estate_office")],
        "XII": [(1, "19_trinity_roundelay"), (7, "19b_window_watching")], "XIII": [(1, "20_match_finger"), (6, "21_steward_tea")],
        "XIV": [(1, "22_meadow_fall"), (20, "22b_drawing_room_varvara"), (27, "23_knitting_lamp"), (38, "23b_bedside_hands")],
        "XV": [(1, "24_bedside_reading"), (3, "24b_hazel_bush"), (7, "24c_hard_labour")], "XVI": [(1, "25_rain_village"), (16, "26_hut_in_rain")],
        "XVII": [(1, "27_liza_doorway"), (5, "27b_uncle_confession"), (20, "27c_rain_window")], "XVIII": [(1, "28_crimea_coast")], "XIX": [(1, "29_election_road"), (6, "30_threshing_barn")],
        "XX": [(1, "31_garden_brooding"), (2, "31b_study_lamp"), (9, "32_cabinet_door")], "XXI": [(1, "33_wife_asks"), (14, "34_mourning_house")],
        "XXI-B": [(1, "35_icon_prayer"), (4, "36_barn_threshing"), (22, "37_prison_road")]}
for f in sorted(glob.glob("tr/*.txt")):
    out, part, n = [], None, 0
    for line in open(f, encoding="utf-8").read().split("\n"):
        if line.startswith("@"):
            continue
        if line.startswith("== "):
            part, n = line[3:].strip(), 0; out.append(line); continue
        if line.strip():
            n += 1
            for p, art in PLAN.get(part, []):
                if p == n:
                    out.append("@" + art)
        out.append(line)
    open(f, "w", encoding="utf-8").write("\n".join(out))
print("marks:", sum(len(v) for v in PLAN.values()))

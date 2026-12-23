"""Where the picture changes: (part, paragraph, picture). A part with no entry keeps the picture before it.
Pictures are symbolic (the sun, the sky, silhouettes, rooms, the red laugh): nothing graphic. A name may be used twice when the story returns to a place."""
PLAN = [
    # episode 1: the march, the battery, the wire, the hospital train
    ("I", 1, "march_sun"), ("I", 3, "blue_wallpaper"), ("I", 5, "ghost_ranks"), ("I", 8, "dark_pupils"), 
    ("II", 1, "battery"), ("II", 2, "lamp_decanter"), ("II", 4, "first_rain"), ("II", 8, "red_laugh_born"),
    ("IV", 1, "wire_coils"), ("IV", 11, "medal_cot"),
    ("IV", 22, "samovar_dusk"), ("IV", 28, "dark_circle"), ("IV", 53, "shadow_over_world"),
    ("V", 1, "sleeping_tent"), ("V", 7, "dark_train"), ("V", 24, "glow_beyond_hills"),
    ("V", 50, "groaning_sky"), ("V", 58, "lanterns_field"), ("V", 69, "raised_finger"), ("V", 86, "alone_in_field"),
    # episode 2: the hospital, home, the brother
    ("VI", 1, "own_uniforms"), ("VI", 5, "ward_smoke"), ("VI", 27, "ward_whisper"), ("VI", 43, "wild_fires"), ("VI", 47, "shadow_at_door"),
    ("VIII", 1, "samovar_home"), ("VIII", 7, "lamp_decanter"), ("VIII", 15, "silent_family"), 
    ("VIII", 36, "made_bed"),
    ("IX", 1, "bath"), ("IX", 15, "newspapers_knife"), ("IX", 25, "books_desk"), ("IX", 27, "trembling_hand"),
    ("IX", 35, "inspiration_sun"),
    ("X", 2, "writing_night"), ("X", 7, "fly_window"),
    ("XI", 1, "prisoners_gate"), ("XI", 7, "black_eyes_window"),
    ("XII", 1, "empty_chair"), ("XII", 2, "black_carriages"),
    ("XIII", 1, "six_in_line"),
    # episode 3: the theatre, dreams, the letter, the window
    ("XIV", 1, "theatre_rows"), ("XIV", 4, "fire_vision"), ("XIV", 13, "night_clouds_telegram"),
    ("XV", 1, "children_play"), ("XV", 7, "small_hands_wall"), ("XV", 11, "red_laugh_over_bed"),
    ("XVI", 1, "eighth_day_storm"), ("XVI", 2, "phantom_ranks"), ("XVI", 8, "grey_officer_clocks"),
    ("XVI", 10, "two_hands"), ("XVI", 29, "pen_by_night"),
    ("XVIII", 1, "envelope_road"), ("XVIII", 4, "crows_sky"), ("XVIII", 7, "photograph_card"), ("XVIII", 12, "crows_accuse"),
    ("XIX", 1, "banner_square"), ("XIX", 6, "log_stacks_red"), ("XIX", 7, "blind_streets"), 
    ("XIX", 17, "match_dark"), ("XIX", 20, "kennel_window"), ("XIX", 28, "figure_in_chair"),
    ("XIX", 36, "red_field_window"), ("XIX", 41, "pink_light"), ("XIX", 49, "red_laugh_window"),
]

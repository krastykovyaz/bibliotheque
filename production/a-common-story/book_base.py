#!/usr/bin/env python3
"""Writes the fixed fields of book.json (run once, then build_inputs.py adds parts, scenes, art), plus the picture data (alt, focus, fx) and the episodes."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B = json.load(open("book.json", encoding="utf-8")) if os.path.exists("book.json") else {}
RU_NAMES = B.get("ru", {}).get("names")      # written by build_inputs.py: kept
B.update({
 "slug": "a-common-story", "prefix": "A_Common_Story", "lang": "en", "title": "A Common Story", "author": "Ivan Goncharov", "author_ru": "Иван Гончаров",
 "year": 1847, "title_original": "Обыкновенная история",
 "publication_note": "first published in «Современник» (The Contemporary), 1847",
 "source_note": "Text from ru.wikisource.org, after I. A. Goncharov, Collected Works in eight volumes, vol. 1 (Moscow: Goslitizdat, 1952). The complete novel: Part One (Parts I to XIII here), Part Two (Parts XIV to XXVII) and the Epilogue (Part XXVIII), translated paragraph for paragraph.",
 "translated_from": "the Russian original",
 "thumb_art": "petersburg_street", "thumb_position": "50% 50%", "thumb_sub": "A NOVEL<br>FULL-CAST AUDIOBOOK",
 "cover_bg": ["#171c3a", "#c9b48a"],
 "summary": "A romantic young man leaves his mother's country estate for Petersburg, where his dry, practical uncle sets out to cure him of dreams, love and poetry. Goncharov's first novel, funny and bitter at once.",
 "site_description": "Alexander Aduyev, twenty and full of poetry, leaves his doting mother in the village of Grachi for Petersburg, where his uncle Pyotr Ivanych, a cool man of business, tries to cure him of friendship, love and verse. Goncharov's 1847 novel, complete and unabridged, in a full-cast audiobook in English: both parts and the Epilogue, in fourteen videos.",
 "tags": ["Goncharov", "Ivan Goncharov", "A Common Story", "An Ordinary Story", "Oblomov author", "audiobook", "full cast audiobook", "classic literature", "Russian literature", "19th century novel", "public domain", "English audiobook"],
 "hashtags": "#Goncharov #audiobook #classicliterature #Russianliterature #publicdomain",
 "playlist": "PLVuswr3XMg9E",
 "text_note": "The complete novel, unabridged: Part One (here Parts I to XIII), Part Two (Parts XIV to XXVII) and the Epilogue, translated paragraph for paragraph. The division into 28 titled parts was made for this edition.",
 "ru": {"title": "Обыкновенная история", "author": "Иван Гончаров", "note": "Полный текст романа для чтения: обе части и эпилог, без сокращений. Деление на 28 частей с названиями сделано для этого издания.",
        "source_note": "Текст с ru.wikisource.org, по изданию: И. А. Гончаров, Собрание сочинений в восьми томах, т. 1 (М.: Гослитиздат, 1952). Роман дан полностью: первая часть (части I–XIII здесь), вторая часть (части XIV–XXVII) и эпилог (часть XXVIII).",
        "contents": "Содержание", "back": "О тексте", "small": "Текст романа находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Молодой романтик Александр Адуев уезжает от матери из деревни Грачи в Петербург, где его сухой и деловитый дядя Пётр Иваныч берётся излечить его от мечтательности, дружбы, любви и стихов. Первый роман Гончарова, смешной и горький одновременно."},
})
if RU_NAMES: B["ru"]["names"] = RU_NAMES
ART = B.get("art_desc", {})
B["art_alt"] = {k: re.split(r"(?<=[.;:]) ", v if isinstance(v, str) else v[0])[0].rstrip(".")[:170] for k, v in ART.items()}
fo = [[[0.3, 0.55], [0.72, 0.5], [0.5, 0.72]], [[0.68, 0.55], [0.3, 0.5], [0.5, 0.7]], [[0.5, 0.6], [0.2, 0.45], [0.8, 0.5]], [[0.38, 0.7], [0.75, 0.6], [0.55, 0.4]]]
B["focus"] = {k: fo[i % 4] for i, k in enumerate(sorted(ART))}
FLICKER = ("night_bedroom uncle_study_night alexander_fireplace boudoir_fireplace tafaeva_boudoir supper_table evening_parlor agrafena_room uncle_study_shards lyubetsky_drawing_room "
           "friend_card_party reading_scraps uncle_pacing mother_letter aunt_nephew_sofa letter_reading fireside_commission yulia_alexander_sofa magic_circle_visions restaurant_revels "
           "fireside_confession heavy_cross nephew_accuses uncle_sermon village_church_vespers alexander_desk_candle").split()
B["fx"] = {k: "flicker" for k in FLICKER if k in ART}
B["fx"]["autumn_riverbank"] = "leaves"; B["fx"]["cab_liteynaya"] = "snow"
# fourteen videos, cut at part boundaries (the voices run at about 170 words a minute, so each is 38 to 65 minutes)
E = [("The Last Morning at Grachi", "Anna Pavlovna sees her only son off to Petersburg: the packing, the tearful breakfast and the farewell at the birch grove.", "I", "II", "grove_road"),
     ("The Uncle and the Nephew", "Alexander arrives in Petersburg with letters, poems and plans, and finds an uncle who has no use for any of them.", "III", "IV", "uncle_study"),
     ("The Truth Dictated", "The uncle puts his nephew to work, and the young man meets the office, the letters home and the first lessons in reality.", "V", "VI", "department_hall"),
     ("The Reducing Glass", "Alexander, fresh from his first disenchantments, is taken in hand again and finds a summer house on the Neva where a girl is waiting.", "VII", "VIII", "dacha_garden_gate"),
     ("Nadenka: Yes or No", "Alexander in love: moonlight, verses and rowing on the river; then a glittering rival rides up to the gate, and a question that Nadenka will not answer.", "IX", "XI", "river_boat"),
     ("Midnight Visitor", "A bitter night in the uncle's study, a duel talked away over a late supper, and the aunt's gentle word. The end of Part One of the novel.", "XII", "XIII", "uncle_study_night"),
     ("A Lesson in Friendship", "Part Two of the novel opens a year later: the aunt's quiet sorrow among her velvet, a friend with no time for friendship, and the uncle's evening lesson on friends, fables and a mother's letter.", "XIV", "XV", "aunt_alone_velvet"),
     ("The Burnt Manuscript", "An editor's verdict, a bonfire of poems and stories, and a commission from the uncle: to draw the young widow Yulia Tafaeva away from his partner Surkov.", "XVI", "XVII", "alexander_fireplace"),
     ("A Heart Raised on Novels", "Yulia's upbringing among tutors and French romances, a jealous happiness for two, and the word that ends it: boredom.", "XVIII", "XIX", "yulia_reading_novels"),
     ("The Pike and Antigone", "Alexander gives up career, society and hope for a sofa and a fishing rod, until a girl and her father stop on the bank to watch his float.", "XX", "XXI", "river_fishing"),
     ("The Summerhouse", "Liza by the river, a meeting in the summerhouse that ends in shame, a leap over the parting bridge, and a violin that breaks him open.", "XXII", "XXIII", "garden_arbour_dusk"),
     ("Home at Grachi", "The last argument with the uncle, now bent double by his back; then, eight years after he came, Alexander leaves Petersburg, and his mother waits through a storm for his carriage.", "XXIV", "XXV", "diligence_road"),
     ("Back to the Whirlpool", "Anton Ivanych questions Yevsey over dinner, Anna Pavlovna tries to cure her son with food and prayer, and after a year and a half of quiet he writes to Petersburg again.", "XXVI", "XXVII", "lime_garden_summer"),
     ("The Epilogue", "Some four years later: Pyotr Ivanych, at the height of his career, is ready to give it up for his wife's health, and Alexander arrives with news of his own.", "XXVIII", "XXVIII", "uncle_study_doctor")]
B["episodes"] = [{"title": t, "blurb": b, "from_part": a, "to_part": c, "thumb_art": p} for t, b, a, c, p in E]
if B.get("series_playlist"):       # the playlist of the nine videos of the first, abridged edition: the complete edition gets its own
    B["series_playlist_abridged"] = B.pop("series_playlist")
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["1.I", "1.II", "1.III", "1.IV", "1.V", "2.VI", "2.VII", "2.VIII", "2.IX"]
EN = ["The Black Winter", "Spring in the Garden", "Summer", "The Declaration", "The Wedding", "Winter at Nikolskoe", "Petersburg", "Abroad", "Home Again"]
RU = ["Чёрная зима", "Весна в саду", "Лето", "Объяснение", "Свадьба", "Зима в Никольском", "Петербург", "За границей", "Снова дома"]

ALT = {
    "01_winter_house": "A snowy winter evening at the old country house: Masha in black walks across the snow towards a lit window",
    "01b_masha_alone_room": "In the dim drawing-room Masha in mourning sits near the piano while Katya and little Sonya stay close",
    "02_sergei_arrives": "Sergei Mikhailych arrives by sleigh through the snow and greets Masha and old Katya before the house",
    "03_evening_tea": "Evening tea round the samovar: Katya, Masha and Sonya at the table, Sergei standing with his pipe, old Grigory by the door",
    "04_piano_adagio": "Masha plays the piano by candlelight while Sergei listens standing near the window",
    "04b_talk_by_the_lamp": "By the lamp at the round table Masha and Sergei talk, Katya waits at the edge of the light",
    "04c_hall_farewell": "In the hall at night old Grigory holds a candle as Sergei says good-night to Masha and Katya",
    "05_spring_garden": "A spring night in the garden: Masha in a pale dress stands by the lilac under a full moon",
    "06_terrace_tea": "Tea on the terrace at evening: Katya and Masha at the samovar, Sergei a small figure far down the garden",
    "07_bat_dusk": "Dusk on the terrace: Katya, Masha and Sergei sit by the samovar while a bat flits across the sky",
    "08_nightingales": "A moonlit terrace: Sergei and Masha sit silent while a nightingale sings in the lilac",
    "09_summer_talks": "Summer day among the birches: Sergei and Masha talk on the garden path, books at her feet",
    "09b_simple_coquetry": "In the drawing-room Masha in a rose dress turns before the pier-glass while Katya laughs and Sergei looks on",
    "10_practising_music": "Masha practises at the piano, sheet music before her, while Katya dozes in her chair",
    "11_masha_bed_night": "Night in Masha's bedroom: she sits by a candle at the bed, the clock showing the small hours",
    "12_harvest_bench": "A bench at the edge of the ripe fields: Katya with her knitting, Masha with a basket, little Sonya beside them",
    "13_wild_delight": "In a summer meadow Masha runs ahead laughing, Sergei gestures, Katya sits on a bench with her sewing",
    "14_fruit_garden_wall": "In the fruit garden Sergei reaches up into the cherry trees while Masha and Sonya wait below",
    "15_cherry_tree_shed": "Under a cherry tree by the shed Sergei sits with his hand outstretched while Masha stands among the leaves",
    "16_terrace_love_talk": "On the sunlit terrace Katya, Masha and Sergei sit round a table with cups and books, talking of love",
    "17_mozart_by_candlelight": "Masha plays Mozart by two candles while Sergei, deep in thought, sits back in the dark",
    "18_moonlit_garden": "A moonlit garden walk: Sergei and Masha with Katya stroll under birches towards the pond",
    "19_dawn_after_moonlight": "Dawn after the moonlit night: Masha stands on the terrace as the sun rises over the garden",
    "20_country_church": "The village church: Masha and Katya pray before the icons while the old priest stands at the altar doors",
    "21_masha_at_the_window": "Dusk in the village: Masha stands before a peasant hut with a lit window and a bunch of yellow flowers",
    "22_birthday_morning": "Morning of Masha's birthday: Sergei, Masha and Katya before the house, a cabriolet and horse waiting",
    "23_terrace_declaration": "On the terrace Sergei sits with a sprig of lilac while Masha listens opposite",
    "23b_a_and_b_story": "Sergei stands on the terrace telling the story of A and B while Masha sits and listens",
    "24_tears_on_the_terrace": "On the evening terrace Masha weeps and Sergei bends towards her, while Sonya watches from the window",
    "25_wedding_linen": "The wedding linen: the women of the house sit over a trunk of white cloth in the drawing-room",
    "26_rainy_window_corner": "Rain at the window: Masha and Sergei sit by the piano and candles in the corner of the room",
    "26b_confession_corner": "Masha and Sergei at the piano in the rainy dusk, speaking close and low",
    "27_frost_morning": "A frosty autumn morning: Masha in a shawl walks the white grass among yellow birches",
    "29_cobwebs_field_path": "A field path in late summer, cobwebs floating in the air: Sergei and Masha walk side by side",
    "30_wedding_church": "The wedding: Masha in white and veil and Sergei in black before the priest, Katya and Tatyana Semyonovna looking on",
    "32_nikolskoe_winter": "The newly married pair arrive at Nikolskoe in winter, the old house lit behind them",
    "34_old_house_rooms": "Masha shows the old rooms of the house: Grigory with a bow and Tatyana Semyonovna in grey",
    "35_samovar_tea": "Tea in the evening: Masha and Sergei at the samovar, the tall clock ticking in the corner",
    "36_midnight_supper": "A late supper by candlelight: Masha and Sergei at table, the clock showing past midnight",
    "37_snowed_in": "Snowed in: Masha and Sergei sit in the drawing-room while snow piles up in the window",
    "38_sulking_on_the_sofa": "Masha sulks on the sofa while Sergei sits apart with his papers and books",
    "39_quarrel_in_the_study": "In the study Sergei sits at his papers while Masha stands and speaks sharply to him",
    "39b_but_in_what_way": "By lamplight in the study: Masha asks 'but in what way?' and Sergei, seated, tries to explain",
    "40_walking_in_step": "Spring walk: Sergei and Masha stroll in step on a path between birches",
    "41_petersburg_street": "A snowy Petersburg street with lit windows: Masha and Sergei and a sleigh at the kerb",
    "42_masha_in_society": "A Petersburg drawing-room: Masha in white among ladies and gentlemen of society",
    "43_the_ball": "The ball: Masha in white dances among couples in coloured gowns under chandeliers",
    "44_sleigh_home_from_ball": "A moonlit winter night: Masha and Sergei ride home from the ball in an open sleigh",
    "45_packed_trunks": "Trunks stand packed in the room as Masha and her maid make ready to leave",
    "46_husband_pacing": "At night in the study Sergei paces the floor, the lamp burning",
    "47_the_quarrel": "The quarrel: Masha and Sergei face each other in the dim room, voices raised",
    "47b_loathsome": "After the quarrel Sergei sits bowed in the study, Masha standing near",
    "48_masha_weeps": "Masha weeps in her room, her face in her hands, a night window behind",
    "49_the_rout": "The rout: guests in evening dress crowd the room around Masha",
    "50_cousin_carriage_home": "Princess D. in her dark carriage rolls through the lamp-lit winter street at night",
    "51_two_separate_worlds": "Two worlds: Masha stands alone in the lamp's glow on one side, Sergei sits apart on the other",
    "51b_alone_with_husband": "Masha and Sergei sit alone at the lamp-lit table, speaking quietly",
    "52_nursery_in_ballgown": "In her ballgown Masha bends over the baby's cot in the nursery, the nurse behind her",
    "53_baden_promenade": "The promenade at Baden: Masha with a fan, a lady in blue and a gentleman in pale clothes",
    "54_castle_ruins": "Masha and Sergei walk below a ruined castle on a green hill",
    "55_castle_path": "A path up to the castle: Masha and Sergei walk side by side in the sun",
    "55b_the_button": "On the path Sergei bends towards Masha while a small gold button lies on the ground",
    "56_night_train": "A night train: Masha and Sergei sit by the window of a carriage under the moon",
    "57_heidelberg_hotel": "A hotel room at Heidelberg: Masha at the table with a yellow flower, Sergei by the window",
    "58_cold_house_nikolskoe": "Return to Nikolskoe in autumn: the cold house, Masha, Sergei, old Grigory and Katya on the drive",
    "59_pokrovskoe_two_cots": "Two small cots stand in the room as Masha and Sergei stand together",
    "60_masha_at_the_piano": "Masha at the piano with Sergei listening, the room warm and lit",
    "61_terrace_before_the_rain": "The terrace under heavy clouds before the rain, Masha and Sergei sitting together",
    "62_the_rain_on_the_terrace": "Rain falling on the terrace: Masha and Sergei stand facing each other, a puddle at their feet",
    "63_tears_on_the_bench": "On a garden bench in the rain Masha weeps and Sergei sits beside her",
    "63b_covering_her_face": "Masha covers her face on the bench in the grey light as Sergei bends near",
    "64_after_the_storm_talk": "After the storm: Masha and Sergei sit and talk on the bench under a golden sky",
    "65_nurse_with_vanya": "On the terrace the nurse brings little Vanya, Masha and Sergei beside them",
    "66_baby_vanya_smiles": "In the nursery little Vanya smiles in his cot, Masha, Sergei and the nurse around him",
}

D = [[0.5, 0.6], [0.3, 0.65], [0.72, 0.62]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_winter_house": [[0.3, 0.7], [0.75, 0.5], [0.5, 0.55]], "02_sergei_arrives": [[0.45, 0.65], [0.7, 0.7], [0.2, 0.75]], "04_piano_adagio": [[0.3, 0.68], [0.45, 0.45], [0.8, 0.7]],
    "05_spring_garden": [[0.5, 0.65], [0.15, 0.4], [0.7, 0.5]], "08_nightingales": [[0.3, 0.7], [0.88, 0.6], [0.8, 0.15]], "14_fruit_garden_wall": [[0.5, 0.6], [0.86, 0.8], [0.3, 0.55]],
    "15_cherry_tree_shed": [[0.38, 0.62], [0.78, 0.75], [0.6, 0.2]], "18_moonlit_garden": [[0.55, 0.85], [0.56, 0.1], [0.3, 0.7]], "21_masha_at_the_window": [[0.36, 0.65], [0.65, 0.65], [0.5, 0.2]],
    "30_wedding_church": [[0.38, 0.65], [0.62, 0.65], [0.5, 0.3]], "32_nikolskoe_winter": [[0.5, 0.5], [0.75, 0.72], [0.2, 0.9]], "37_snowed_in": [[0.4, 0.55], [0.74, 0.65], [0.5, 0.25]],
    "41_petersburg_street": [[0.3, 0.75], [0.5, 0.3], [0.75, 0.8]], "43_the_ball": [[0.55, 0.7], [0.2, 0.7], [0.88, 0.75]], "44_sleigh_home_from_ball": [[0.42, 0.75], [0.78, 0.2], [0.65, 0.8]],
    "52_nursery_in_ballgown": [[0.7, 0.88], [0.35, 0.6], [0.5, 0.5]], "54_castle_ruins": [[0.3, 0.6], [0.55, 0.7], [0.75, 0.4]], "55b_the_button": [[0.52, 0.68], [0.35, 0.5], [0.7, 0.55]],
    "56_night_train": [[0.5, 0.75], [0.8, 0.12], [0.3, 0.5]], "62_the_rain_on_the_terrace": [[0.4, 0.7], [0.65, 0.7], [0.5, 0.3]], "66_baby_vanya_smiles": [[0.44, 0.78], [0.62, 0.62], [0.25, 0.6]],
})
FX = {"01_winter_house": "snow", "02_sergei_arrives": "snow", "32_nikolskoe_winter": "snow", "41_petersburg_street": "snow", "44_sleigh_home_from_ball": "snow", "50_cousin_carriage_home": "snow",
      "37_snowed_in": "snow", "62_the_rain_on_the_terrace": "rain", "63_tears_on_the_bench": "rain", "63b_covering_her_face": "rain", "26_rainy_window_corner": "rain",
      "04_piano_adagio": "flicker", "17_mozart_by_candlelight": "flicker", "36_midnight_supper": "flicker", "04b_talk_by_the_lamp": "flicker", "39b_but_in_what_way": "flicker",
      "46_husband_pacing": "flicker", "47b_loathsome": "flicker", "20_country_church": "flicker", "30_wedding_church": "flicker", "11_masha_bed_night": "flicker", "35_samovar_tea": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org (the 1979 Collected Works in 22 volumes, vol. 3), compared word for word with az.lib.ru; eleven plain scanning slips were mended, "
          "spelling is modernised as in the Wikisource text, and Tolstoy’s French is kept. The novel has two parts and nine chapters numbered I-IX straight through; the chapter titles were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (Собрание сочинений в 22 томах, т. 3, 1979), сверенный слово в слово с az.lib.ru; исправлено одиннадцать явных опечаток распознавания, "
          "орфография современная, как в Викитеке, французские фразы Толстого сохранены. В романе две части и девять глав с общей нумерацией I-IX; названия глав сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("Family_Happiness_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"1.I": "01_winter_house", "1.II": "05_spring_garden", "1.III": "12_harvest_bench", "1.IV": "23_terrace_declaration", "1.V": "30_wedding_church",
       "2.VI": "35_samovar_tea", "2.VII": "43_the_ball", "2.VIII": "54_castle_ruins", "2.IX": "62_the_rain_on_the_terrace"}
FIGS = [fig("04_piano_adagio", "The Adagio", "Адажио"), fig("08_nightingales", "Nightingales", "Соловьи"), fig("15_cherry_tree_shed", "The cherry tree", "Вишнёвое дерево"),
        fig("18_moonlit_garden", "The moonlit garden", "Лунный сад"), fig("20_country_church", "The village church", "Сельская церковь"), fig("27_frost_morning", "A frosty morning", "Морозное утро"),
        fig("37_snowed_in", "Snowed in", "Заметено снегом"), fig("41_petersburg_street", "Petersburg", "Петербург"), fig("47_the_quarrel", "The quarrel", "Ссора"),
        fig("53_baden_promenade", "Baden", "Баден"), fig("59_pokrovskoe_two_cots", "Two cots", "Две постели"), fig("66_baby_vanya_smiles", "Little Vanya", "Маленький Ваня")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "family-happiness",
    "prefix": "Family_Happiness",
    "lang": "en",
    "title": "Family Happiness",
    "author": "Leo Tolstoy",
    "author_ru": "Лев Толстой",
    "year": 1859,
    "title_original": "Семейное счастие",
    "publication_note": "first published in 1859 in «Русский вестник»; told in the first person by a young woman looking back on the first years of her marriage",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": ART,
    "figures": FIGS,
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["Pokrovskoe, Nikolskoe", "two country estates: Masha’s family home, and the old house of her husband, where the newly married couple spend their first winter."],
        ["Sergei Mikhailych", "the form of address by first name and patronymic, Sergei son of Mikhail; Masha calls him so, with the polite ‘you’, until their closeness breaks the habit."],
        ["Marya Alexandrovna, Masha", "the narrator: Marya, daughter of Alexander. Masha is her familiar name, Mashenka the fond one."],
        ["Katya", "Katerina Karlovna, the old governess, who has raised Masha and her sister Sonya."],
        ["guardian", "after the death of her father Sergei Mikhailych, an old friend of the family, looks after the orphans’ estate."],
        ["samovar", "the Russian tea urn, round which the family gathers at evening."],
        ["Adagio, Mozart, Beethoven", "the music played at the piano: the ‘Moonlight’ Sonata’s slow movement and Mozart’s pieces are the language of the couple’s feelings."],
        ["A and B", "the story Sergei tells of an old man and a young girl, to say indirectly what he feels for Masha."],
        ["Nikolskoe, estate manager", "the old house keeps a steward, Grigory, and Sergei’s mother Tatyana Semyonovna, the old lady in the house."],
        ["Petersburg society, a rout", "the world of balls and big evening parties, where a young wife of Masha’s looks is courted; ‘rout’ is a large crowded party."],
        ["Baden, Heidelberg", "the German spa and university town, where the couple travel after Petersburg."],
        ["verst", "an old Russian measure of distance, about a kilometre."]],
    "thumb_art": "30_wedding_church",
    "thumb_position": "50% 60%",
    "thumb_sub": "A NOVEL<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#3a2a22", "#1c1a12"],
    "summary": "A young woman tells how she was loved and loved in return, how a happy marriage began, how it nearly broke on Petersburg balls and idle pride, and how a quieter happiness was found. Tolstoy’s early novel of the first years of a marriage.",
    "site_description": "Seventeen-year-old Masha, left an orphan at a country estate, is helped through her grief by her father’s old friend Sergei Mikhailych, nearly twice her age. Spring brings music, moonlight and a love neither can name, then a wedding. But a season in Petersburg society, jealousy, wounded pride and a journey abroad drive the young couple apart, until they return to the quiet country house and learn what family happiness really is. Tolstoy wrote it at thirty-one; it is told by Masha herself.",
    "tags": ["Tolstoy", "Leo Tolstoy", "Family Happiness", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "love story", "marriage", "public domain", "English audiobook"],
    "hashtags": "#Tolstoy #audiobook #classicliterature #russianliterature #lovestory #publicdomain",
    "episodes": [
        {"title": "Winter and Spring", "from_part": "1.I", "to_part": "1.II", "thumb_art": "05_spring_garden",
         "blurb": "After her father’s death Masha, in mourning, is visited by Sergei Mikhailych, and with the spring music and moonlit gardens begin to change everything.",
         "title_ru": "Зима и весна",
         "blurb_ru": "После смерти отца Маша в трауре, и к ней приезжает Сергей Михайлыч; с весной музыка и лунные сады начинают всё менять."},
        {"title": "Summer and Declaration", "from_part": "1.III", "to_part": "1.IV", "thumb_art": "23_terrace_declaration",
         "blurb": "Harvest days, cherries, Mozart by candlelight: the summer of a love that neither will name, until on Masha’s birthday it is said.",
         "title_ru": "Лето и объяснение",
         "blurb_ru": "Дни сенокоса, вишни, Моцарт при свечах: лето любви, которую никто не называет, пока в день рождения Маши слово не сказано."},
        {"title": "Wedding and Winter", "from_part": "1.V", "to_part": "2.VI", "thumb_art": "30_wedding_church",
         "blurb": "The wedding, the first winter at Nikolskoe, snowed-in evenings, first small quarrels and the first doubts.",
         "title_ru": "Свадьба и зима",
         "blurb_ru": "Свадьба, первая зима в Никольском, вечера в снегу, первые небольшие ссоры и первые сомнения."},
        {"title": "Petersburg", "from_part": "2.VII", "to_part": "2.VIII", "thumb_art": "43_the_ball",
         "blurb": "Balls, society and a bitter quarrel, then a journey abroad to Baden and Heidelberg, where the couple grow further apart.",
         "title_ru": "Петербург",
         "blurb_ru": "Балы, свет и горькая ссора, затем поездка за границу, в Баден и Гейдельберг, где супруги отдаляются всё больше."},
        {"title": "Home Again", "from_part": "2.IX", "to_part": "2.IX", "thumb_art": "62_the_rain_on_the_terrace",
         "blurb": "Back in the country house: the cold rooms, the rain, tears on a bench and a baby’s smile teach what family happiness is.",
         "title_ru": "Снова дома",
         "blurb_ru": "Возвращение в деревенский дом: холодные комнаты, дождь, слёзы на скамье и улыбка ребёнка открывают, что такое семейное счастье."}],
    "ru": {
        "title": "Семейное счастие",
        "author": "Лев Толстой",
        "names": dict(zip(K, RU)),
        "note": "Роман 1859 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Семнадцатилетняя Маша, оставшись сиротой в деревенском имении, находит поддержку в старом друге отца Сергее Михайлыче, почти вдвое старше неё. Весна приносит музыку, лунные ночи и любовь, которую оба не решаются назвать, затем свадьбу. Но петербургский свет, ревность, уязвлённая гордость и поездка за границу разводят молодых супругов, пока они не возвращаются в тихий деревенский дом и не узнают, что такое семейное счастие. Рассказ ведёт сама Маша.",
        "thumb_sub": "РОМАН<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Толстой #аудиокнига #русскаяклассика #любовь #общественноедостояние",
        "tags": ["Толстой", "Лев Толстой", "Семейное счастие", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "роман", "о любви", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")

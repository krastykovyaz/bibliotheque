#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
EN = ["The Britchka on the Post Road", "The Sleeping Steppe", "The Inn of Moisei", "Night on the Road", "The River and the Village", "Fires in the Night", "The Storm", "The Town"]
RU = ["Бричка на почтовой дороге", "Сонная степь", "Постоялый двор Моисея", "Ночь в дороге", "Река и село", "Костры в ночи", "Гроза", "Город"]

ALT = {
 "01_britchka_departs": "A battered britchka drives out of a district town on a July morning, three travellers on board and a boy in a red shirt, poplars and a church behind",
 "02_town_edge_cemetery": "The edge of the town: a cemetery with white crosses and cherry trees, a brick factory chimney and the britchka rolling past",
 "03_steppe_dawn": "The steppe at sunrise: a windmill and burial mounds on the horizon, a wide dusty road and the britchka under a pink sky",
 "04_steppe_noon_heat": "Noon heat on the steppe: shimmering air, a stone idol, burial mound, a lark in the sky and the britchka small on the road",
 "05_haycart_poplar": "A loaded hay-cart and the britchka on the road beneath a tall lone poplar, haystacks in a golden field",
 "06_sheepdogs": "A flock of sheep with an old shepherd, three big white sheepdogs rushing at the passing britchka",
 "07_windmill_wing": "A windmill with turning sails beside the road, a hut and the britchka passing",
 "08_spring_halt": "A halt by a spring among grey stones in the steppe: the horses unharnessed, the travellers resting by clear water",
 "08a_fr_christopher_latin": "Father Christopher, in his long grey coat, talks to Kuzmichov over a spread cloth while Yegorushka listens",
 "08b_sleepers_robinson": "The old men asleep in the grass, Yegorushka alone and bored beside them, the horses grazing",
 "09_song_of_the_grass": "Yegorushka lies in the tall dry grass, hearing the steppe sing; a village and a woman with a pail in the distance",
 "09b_tit_on_stone": "A barefoot boy, Tit, sits on a great grey stone while Yegorushka and the britchka stand near",
 "10_deniska_grasshopper": "Deniska the driver holds a green grasshopper while Yegorushka watches, the britchka far behind",
 "10b_psalter_east": "At the eastern edge of the steppe Father Christopher prays the psalter at sunrise, Kuzmichov beside him",
 "11_whirlwind_steppe": "A tall dust whirlwind spins across the steppe among rolling tumbleweeds, a bustard and the britchka on the road",
 "15_inn_dusk": "Dusk at the Jewish inn: the long low house with the lamp-lit windows, Moisei bowing at the door, the britchka before it",
 "16_inn_room_gloom": "The dim inn room with a table, stools, a sofa and a lamp; Moisei stands in the shadow",
 "17_solomon_tray": "Solomon brings in the tea tray while Father Christopher and Kuzmichov sit at the table",
 "17b_moisei_tea_talk": "Moisei talks at the tea table with the travellers; Yegorushka stands beside Kuzmichov",
 "18_compressed_air": "Father Christopher talks eagerly across the table to Moisei, the lamp burning in the stuffy room",
 "19_counting_money": "Kuzmichov counts banknotes on the table under the lamp while Father Christopher, Yegorushka and Solomon look on",
 "20_moisei_wife_bedroom": "The bedroom of the inn: Rosa, Moisei’s wife, with a candle and four little children in the bed, Yegorushka looking on",
 "21_solomon_speaks": "Solomon, a short red-haired man, speaks proudly to the two old men at the table",
 "21b_moisei_apology": "Moisei bows and apologizes to Kuzmichov and Father Christopher; Yegorushka stands between them",
 "22_countess_enters": "The Countess Dranitsky sweeps in in black; Moisei bows, the travellers and Solomon stare",
 "23_countess_carriage": "The Countess’s carriage at night with lamps, two black horses and Solomon waiting by the inn",
 "24_night_ride_box": "Yegorushka rides on the box beside Deniska at dusk, a red glow behind the hills",
 "25_moonlit_steppe": "A moonlit steppe: the britchka on the road, a few dark figures and burial mounds under silver stars",
 "25b_moon_rises_figures": "The moon rises over the mounds; black figures stand on the steppe like watchers",
 "26_wagon_train_night": "A night train of wool wagons on the road, Panteley walking beside; Kuzmichov and Deniska watch",
 "27_wide_road_sunrise": "A wide road at sunrise with telegraph poles, a distant church and farms; Yegorushka sits on a bale of a wool wagon",
 "28_panteley_barefoot": "Old Panteley walks barefoot beside the wagon; Yegorushka sits on the wool bales above him",
 "28b_panteley_three_wits": "Panteley talks and raises his hands; Yegorushka listens from the load",
 "29_dymov_snake": "The carter Dymov holds a grass snake; Kiryukha and Vasya shrink back, wagons behind",
 "30_carters_trio": "Panteley, Emelyan and Vasya walk together beside the wagon on the dusty road",
 "31_well_with_crane": "A well with a long crane at a village; the carters draw water, Yegorushka beside them",
 "32_vasya_sees_fox": "Vasya points at a red fox in the grass while the carters stand near their wagon",
 "33_bathing_river": "The carters bathe in the river under willows while Yegorushka splashes at the bank",
 "34_fishing_seine": "The carters drag a net through the shallows: Dymov, Kiryukha and Stepka bent over the water",
 "35_bucket_of_fish": "A bucket of silver fish carried by Stepka, Vasya and Yegorushka beside a willow",
 "36_village_church": "The inside of the village church with candles and the golden iconostasis, peasants standing at prayer",
 "37_village_shop": "The village shop: shelves of bread, boots and rope, the shopkeeper behind his counter and Yegorushka",
 "38_fish_porridge": "Evening by the camp fire: the cauldron of fish porridge, the carters sitting round it, Yegorushka among them",
 "38b_past_splendour_talk": "At the camp fire old Panteley tells of the old days while the others listen",
 "40_cart_sunset_stars": "Yegorushka rides the wool wagon at sunset, the first stars over the plain",
 "42_night_fire_cross": "A night fire beside the road with a leaning wooden cross, the carters sitting around",
 "42b_lonely_grave": "A great cross on a lonely grave under the moon; the carters talk by the fire in the distance",
 "43_robbers_cellar": "A dim cellar with a barred window, robbers with red shirts and knives in the lamplight",
 "43b_knives_in_cellar": "Three robbers in the cellar with their knives raised, as the carters tell the old tale",
 "44_cook_woman_warns": "At night a woman at the door of a house warns Panteley; the lamp shines in the window",
 "44b_silence_at_fire": "The carters fall silent by the fire, with crosses in the dark behind them",
 "44c_vasya_hears_steps": "Vasya listens in the dark for footsteps; a pale figure stands far off",
 "45_konstantin_appears": "Konstantin comes to the fire with a gun and a dead bustard; the carters gather round",
 "46_konstantin_in_love": "Konstantin sits by the fire telling of the girl he loves, the carters listening",
 "46b_konstantin_courtship": "Konstantin and a girl in red by the river at evening, a heart floating above",
 "47_emelyan_cannot_sing": "Emelyan tries to sing by the fire, raising his hands, the carters around",
 "48_yegorushka_dreams_countess": "Yegorushka sleeps on the wool wagon and dreams of the Countess in black",
 "49_dawn_armenian_farms": "Dawn over the Armenian farms with red roofs, wagons on the road and a rider approaching",
 "50_varlamov_rides_past": "Varlamov rides his horse past the wagons in the morning, Yegorushka watching from the load",
 "51_camp_sultry": "A sultry evening camp under a red moon, the carters resting around a fire",
 "52_dymov_throws_spoon": "Dymov throws a spoon in anger by the fire as Emelyan flinches",
 "53_yegorushka_cries_beat_him": "Yegorushka in tears points at Dymov, who stands over him, a lightning flash behind",
 "54_dymov_skushno": "Dymov stands by the wagon bored and restless, lightning in the clouds",
 "55_storm_gathers": "Black clouds gather over the steppe, lightning forks, wagons and carters waiting",
 "56_lightning_road": "Lightning splits the night sky over the road; Yegorushka under a rug on the wagon",
 "56b_thunder_crash": "A thunderclap and double lightning; Yegorushka crouches under a rug on the wagon",
 "57_three_giants": "In the lightning three black giants stand on the steppe with lances; Yegorushka sees them from the wagon",
 "58_hut_old_woman": "A hut at night: an old woman, Yegorushka and Panteley by a lamp, lightning in the window",
 "58b_melon_and_knife": "A table with a melon and a knife in the lamplight; the old woman and Yegorushka",
 "59_fever_dreams": "Yegorushka in a fever, dreaming of Tit, the priest and a windmill",
 "60_cowshed_dog": "Yegorushka lies in a cowshed with a great white dog standing over him in the morning light",
 "61_bridge_steamer_city": "A steamer on the river, a bridge and a town on the hill with church towers; the wagon ahead",
 "62_merchants_yard_arrival": "The merchant’s yard in the town: wagons, Deniska and Yegorushka among the tall buildings",
 "63_hotel_room_tea": "A hotel room with tea: Father Christopher, Kuzmichov and Yegorushka at the table",
 "64_oil_and_vinegar": "Yegorushka and Father Christopher in a room lit by a small lamp, as they eat bread with oil",
 "65_morning_caviar": "Morning in the hotel room: caviar and tea, the sun at the window",
 "65b_study_advice": "Father Christopher advises Yegorushka over the morning table",
 "66_city_hill_boulevard": "Kuzmichov and Yegorushka walk along the boulevard on the town hill, trees and roofs around",
 "67_asking_directions": "Kuzmichov asks an old man the way in the street; Yegorushka waits",
 "68_gate_hens_dog": "A gate with hens and a red dog in the garden; Nastasya Petrovna with Yegorushka and Kuzmichov",
 "69_katka_sewing_room": "The sewing room with a little girl, Katya, and Yegorushka sitting beside her",
 "70_evening_nastasya_lamp": "Evening in the room: Nastasya Petrovna and Yegorushka at the table under the lamp",
 "71_farewell_morning": "The farewell in the morning: Kuzmichov, Father Christopher and Nastasya say goodbye to Yegorushka",
 "72_bench_new_life": "Yegorushka alone on a bench before the school, a new life beginning, a road and trees behind",
}
D = [[0.5, 0.58], [0.3, 0.65], [0.72, 0.62]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
 "01_britchka_departs": [[0.36, 0.7], [0.55, 0.6], [0.2, 0.4]], "03_steppe_dawn": [[0.55, 0.85], [0.27, 0.55], [0.8, 0.6]], "04_steppe_noon_heat": [[0.5, 0.12], [0.5, 0.78], [0.2, 0.7]],
 "09_song_of_the_grass": [[0.19, 0.85], [0.75, 0.5], [0.5, 0.7]], "15_inn_dusk": [[0.55, 0.62], [0.24, 0.78], [0.8, 0.55]], "20_moisei_wife_bedroom": [[0.35, 0.7], [0.55, 0.9], [0.8, 0.8]],
 "22_countess_enters": [[0.47, 0.75], [0.28, 0.7], [0.8, 0.7]], "23_countess_carriage": [[0.57, 0.7], [0.8, 0.8], [0.25, 0.8]], "29_dymov_snake": [[0.4, 0.78], [0.72, 0.9], [0.9, 0.82]],
 "33_bathing_river": [[0.5, 0.7], [0.3, 0.82], [0.8, 0.75]], "38_fish_porridge": [[0.5, 0.88], [0.25, 0.9], [0.8, 0.9]], "43_robbers_cellar": [[0.5, 0.65], [0.2, 0.8], [0.8, 0.8]],
 "45_konstantin_appears": [[0.64, 0.78], [0.3, 0.88], [0.5, 0.9]], "56_lightning_road": [[0.56, 0.2], [0.33, 0.8], [0.7, 0.85]], "57_three_giants": [[0.7, 0.55], [0.3, 0.8], [0.9, 0.5]],
 "72_bench_new_life": [[0.3, 0.8], [0.75, 0.6], [0.5, 0.5]],
})
FX = {"55_storm_gathers": "rain", "56_lightning_road": "rain", "56b_thunder_crash": "rain", "57_three_giants": "rain", "58_hut_old_woman": "flicker", "58b_melon_and_knife": "flicker",
      "16_inn_room_gloom": "flicker", "17_solomon_tray": "flicker", "17b_moisei_tea_talk": "flicker", "18_compressed_air": "flicker", "19_counting_money": "flicker", "20_moisei_wife_bedroom": "flicker",
      "38_fish_porridge": "flicker", "38b_past_splendour_talk": "flicker", "42_night_fire_cross": "flicker", "42b_lonely_grave": "flicker", "43_robbers_cellar": "flicker", "43b_knives_in_cellar": "flicker",
      "44b_silence_at_fire": "flicker", "44c_vasya_hears_steps": "flicker", "45_konstantin_appears": "flicker", "46_konstantin_in_love": "flicker", "47_emelyan_cannot_sing": "flicker",
      "51_camp_sultry": "flicker", "52_dymov_throws_spoon": "flicker", "53_yegorushka_cries_beat_him": "flicker", "70_evening_nastasya_lamp": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org (the text of the Complete Works, vol. 7, Moscow: Nauka, 1985), compared word for word with az.lib.ru, which has the same edition; six obvious misprints "
          "(Егоргия, пуше, видимо-немдимо, манила, к себе, чго-то, наощупь) were put right and stress marks were removed. The editors’ notes were left out. Chekhov numbered the chapters I-VIII; their titles were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (по Полному собранию сочинений, т. 7, М.: Наука, 1985), сверенный слово в слово с az.lib.ru (то же издание); исправлены шесть явных опечаток "
          "(Егоргия, пуше, видимо-немдимо, манила, к себе, чго-то, наощупь), убраны знаки ударения. Примечания составителей опущены. Главы у Чехова пронумерованы I-VIII; названия глав сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("The_Steppe_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_britchka_departs", "II": "09_song_of_the_grass", "III": "15_inn_dusk", "IV": "25_moonlit_steppe", "V": "33_bathing_river", "VI": "42_night_fire_cross", "VII": "56_lightning_road", "VIII": "72_bench_new_life"}
FIGS = [fig("06_sheepdogs", "The sheepdogs", "Овчарки"), fig("11_whirlwind_steppe", "The whirlwind", "Вихрь"), fig("20_moisei_wife_bedroom", "Rosa’s bedroom", "Спальня Розы"),
        fig("22_countess_enters", "The Countess", "Графиня Драницкая"), fig("29_dymov_snake", "Dymov and the snake", "Дымов и уж"), fig("35_bucket_of_fish", "The bucket of fish", "Ведро с рыбой"),
        fig("43_robbers_cellar", "The robbers’ cellar", "Разбойничий подвал"), fig("45_konstantin_appears", "Konstantin", "Константин"), fig("57_three_giants", "The three giants", "Три великана"),
        fig("61_bridge_steamer_city", "The town at last", "Наконец город"), fig("66_city_hill_boulevard", "The boulevard", "Бульвар")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "the-steppe", "prefix": "The_Steppe", "lang": "en", "title": "The Steppe", "subtitle": "The Story of a Journey", "author": "Anton Chekhov", "author_ru": "Антон Чехов", "year": 1888,
    "title_original": "Степь. История одной поездки",
    "publication_note": "first published in 1888 in the journal «Северный вестник»; Chekhov’s first large work, the story of a nine-year-old boy taken across the southern steppe to school",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": FIGS, "scenes": scenes, "art_alt": ALT, "focus": FOCUS, "fx": FX,
    "glossary": [
        ["britchka", "a light, springless Russian carriage with a folding hood, the cheap way to travel for merchants’ clerks and poor priests."],
        ["verst", "an old Russian measure of distance, about a kilometre (1.07 km)."],
        ["pood", "an old Russian weight of about 16 kilograms; wool is sold by the pood."],
        ["desyatina", "an old Russian land measure, about 1.1 hectares or 2.7 acres."],
        ["kurgan", "an ancient burial mound, the steppe’s long hump of earth; the stone idols (babas) stand on some of them."],
        ["cheban", "the shepherd of the southern steppe."],
        ["Old Believer", "a member of the sects that kept the old Russian church rites after the reform of the 17th century."],
        ["Molokan", "a Russian sect that drinks milk in Lent and rejects icons; Varlamov is said to be staying at a Molokan’s farm."],
        ["Psalter, kathisma", "the book of Psalms, divided into twenty kathismas, read in order at church services."],
        ["Lomonosov", "Mikhail Lomonosov (1711-65), the poor fisherman’s son who became Russia’s first great scientist and poet."],
        ["Mazepa", "the Ukrainian hetman who sided with Sweden against Peter the Great; in the story Emelyan flings the name at Dymov as an insult."],
        ["Armenian", "the Armenian farm-owners were wealthy traders of the south and often held land and flocks."],
        ["bustard", "a big ground-bird of the steppe, hunted for its meat; Konstantin shoots one."]],
    "thumb_art": "57_three_giants", "thumb_position": "50% 60%", "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#241a3a", "#120d1f"],
    "summary": "In a battered britchka a nine-year-old boy, Yegorushka, is taken across the great southern steppe to school in town. Heat, dust, night fires, a storm and the strange people he meets on the way; Chekhov’s first long story, and a hymn to the steppe.",
    "site_description": "On an early July morning a springless britchka rolls out of a district town. In it sit Mr Kuzmichov, a merchant, the old priest Father Christopher and nine-year-old Yegorushka, who is being sent away to school. Behind them lies his mother; before them the steppe: the heat, the singing grass, the old men’s talk, the Jewish inn, the wool wagons and the carters round their night fires. Then comes a great storm. This is Chekhov’s first large work, the story of a journey through the Russia of the south and of a child’s first look at a life that is wide, mysterious and beautiful.",
    "tags": ["Chekhov", "Anton Chekhov", "The Steppe", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "The Britchka and the Sleeping Steppe", "from_part": "I", "to_part": "II", "thumb_art": "03_steppe_dawn",
         "blurb": "From a district town the britchka rolls out into the heat, with the boy Yegorushka, the old priest and the merchant Kuzmichov, over the singing steppe.",
         "title_ru": "Бричка и сонная степь",
         "blurb_ru": "Из уездного города выезжает бричка с мальчиком Егорушкой, старым священником и купцом Кузьмичовым: впереди жаркая поющая степь."},
        {"title": "The Inn of Moisei", "from_part": "III", "to_part": "III", "thumb_art": "17b_moisei_tea_talk",
         "blurb": "At a Jewish inn on the road the travellers drink tea, meet Moisei, Solomon and the Countess Dranitsky, and the boy is left with new faces.",
         "title_ru": "Постоялый двор Моисея",
         "blurb_ru": "На постоялом дворе у еврея путники пьют чай, встречают Моисея, Соломона и графиню Драницкую, и мальчик остаётся один среди новых лиц."},
        {"title": "The Wool Wagons", "from_part": "IV", "to_part": "V", "thumb_art": "28_panteley_barefoot",
         "blurb": "Yegorushka joins the wool wagons: night on the road, old Panteley, the carters, the river and the village church.",
         "title_ru": "Обоз",
         "blurb_ru": "Егорушка попадает в обоз: ночь в дороге, старик Пантелей, возчики, река и сельская церковь."},
        {"title": "Fires in the Night", "from_part": "VI", "to_part": "VI", "thumb_art": "42_night_fire_cross",
         "blurb": "The carters sit by their fires in the dark: tales of robbers, a gun and a bustard, and the young man Konstantin in love.",
         "title_ru": "Костры в ночи",
         "blurb_ru": "Возчики сидят у костров в темноте: рассказы о разбойниках, ружьё и дрофа, и влюблённый Константин."},
        {"title": "The Storm and the Town", "from_part": "VII", "to_part": "VIII", "thumb_art": "57_three_giants",
         "blurb": "A sultry evening ends in a great storm. The boy falls ill, and at last the town and a new life begin.",
         "title_ru": "Гроза и город",
         "blurb_ru": "Душный вечер кончается великой грозой. Мальчик заболевает, и наконец начинаются город и новая жизнь."}],
    "ru": {
        "title": "Степь", "subtitle": "История одной поездки", "author": "Антон Чехов", "names": dict(zip(K, RU)),
        "note": "Повесть 1888 года. Издание для чтения с оригинальными иллюстрациями.", "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Ранним июльским утром из уездного города выезжает рессорная бричка: в ней купец Кузьмичов, старый священник отец Христофор и девятилетний Егорушка, которого отправляют учиться. Позади мать, впереди степь: жара, поющая трава, разговоры стариков, постоялый двор, обоз с шерстью и возчики у ночных костров. Потом приходит великая гроза. Это первое большое произведение Чехова, история одной поездки по югу России и первого взгляда ребёнка на жизнь, широкую, таинственную и прекрасную.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Чехов #аудиокнига #русскаяклассика #степь #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Степь", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")

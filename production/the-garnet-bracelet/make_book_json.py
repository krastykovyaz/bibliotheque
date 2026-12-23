#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII"]
EN = ["Storm and Calm", "The Name-Day", "The Sisters on the Cliff", "The General", "The Gift", "The Prince’s Album", "Night on the Terrace", "Grandfather on Love",
      "The Family Council", "The Visit", "The Letter", "The Lodger’s Room", "Largo Appassionato"]
RU = ["Непогода и тишина", "Именины", "Сёстры на обрыве", "Генерал Аносов", "Подарок", "Альбом князя Василия", "Ночь на террасе", "Дедушка о любви",
      "Семейный совет", "Визит", "Письмо", "Комната Желткова", "Largo Appassionato"]

ALT = {
    "01_storm_coast": "A storm on the Black Sea coast: rain, a lighthouse beam in the fog, a small boat on grey waves and villas on a dark cliff",
    "02_september_calm": "A clear September day: Princess Vera in the garden before a villa, swallows on the telegraph wires and yellow autumn trees",
    "03_garden_flowers": "Vera cutting autumn flowers in the villa garden, a basket at her feet, the sea behind the fence",
    "04_sisters_meet": "Anna arrives in her motor-carriage at the villa gate and the two sisters embrace, the chauffeur standing by",
    "05_cliff_bench": "The two sisters sitting on a bench on the cliff above the sea, sailing ships far below",
    "05b_uchkosh_rock": "A rock platform above the clouds in the Crimea: Anna, her guide and a horse, with the sea far away",
    "06_notebook": "On the vine-covered terrace Anna shows Vera the little antique notebook in old blue velvet with a golden filigree and a chain",
    "08_luka_fish": "The cook Luka carries a white tub with the huge sea-cock, a fish with blue wings; Vera and Anna look on",
    "09_guests_arrive": "General Anosov climbs down from a hired landau at the villa, supported by Vera and Anna, with two officers beside him",
    "10_anosov_soldiers": "A snowy night bivouac on the Balkan pass: soldiers round a fire and the young Anosov beside a red flag",
    "11_anosov_pugs": "The commandant Anosov on a town street with his stick, ear-trumpet and two fat pugs, near a striped guardhouse",
    "12_dinner_table": "The name-day dinner by candlelight: Prince Vasily stands telling a story while the guests laugh round the table",
    "14_dasha_study": "In Vera’s little study the maid Dasha shows a small parcel tied with a pink ribbon",
    "15_bracelet_box": "A red plush case open on a desk, a gold bracelet set with garnets glowing like blood and a folded letter beside it",
    "16_poker_win": "At the poker table the dull Colonel Ponamarev sits before a heap of counters while Anna pouts",
    "18_anna_hussar": "Anna flirts on a couch with the hussar Bakhtinsky while Jenny Reuter plays the piano and Vera looks on",
    "19_album": "Prince Vasily shows his humorous album at the round table to Anosov, his sister and Nikolai",
    "20_album_telegraphist": "The pages of the album, drawn childishly: a girl, a heart pierced by an arrow, doves and a little telegraphist",
    "21_terrace_night": "Night on the terrace: General Anosov in an overcoat with a bottle of red wine between Vera and Anna, candles and moths",
    "22_bucharest_soldiers": "Bucharest long ago: two soldiers offer the young officer a crystal flask of rose oil in a sunlit square",
    "23_bulgarian_girl": "A window with a crystal bottle of goldfish and a canary on a cage, a Bulgarian girl and the young officer",
    "24_night_path": "A dark road under stars: the old general and Vera walk arm in arm, Anna and the hussar far ahead, a lighthouse beam behind",
    "25_anosov_marriage": "A parlour long ago: a young girl with lowered lashes, the young officer at tea, her parents listening at the door",
    "25b_lanterns_ahead": "Close to the old general and Vera on the night road, carriage lanterns glowing far ahead under a crescent moon",
    "26_colonels_wife": "A ballroom: the tall red-haired colonel’s wife in green with her fan, and a boyish ensign serving her",
    "27_railway_ensign": "A night railway line: a goods engine with a blazing lamp and the young ensign running onto the track, the party watching",
    "28_captain_vishnyakov": "A railway carriage at the station: the captain looks out while his wife clings to Lieutenant Vishnyakov",
    "28b_greatcoat_rain": "A rainy camp at night: the captain wraps his greatcoat round the lazy lieutenant by a lantern",
    "29_vera_tells": "Under the moon on the road Vera tells the story of the telegraphist to the old general, who bends his ear-trumpet toward her",
    "30_headlights_farewell": "White headlights on a night road: Gustav’s motor-car, Anna beside him, and the general saying good-bye to Vera",
    "31_family_council": "The drawing-room: Prince Vasily at the card table, Nikolai pacing and gesturing, Vera on the sofa under a palm",
    "32_gendarme_finger": "Nikolai towering with a raised, wagging finger as he mimics the gendarme colonel; Vera winces and Vasily stands by",
    "33_staircase": "A dark staircase with a match flame: Prince Vasily and Nikolai climb to the sixth floor",
    "34_zheltkov_room": "A low room with two round windows like ship’s portholes: Zheltkov stands with his back to the light facing his two visitors",
    "34b_zheltkov_laughs": "Zheltkov laughs and lights a cigarette on the sofa while Nikolai fumes and Prince Vasily draws up a chair",
    "35_zheltkov_plea": "Zheltkov, pale and tall, speaks his heart to Prince Vasily, who listens seated",
    "36_zheltkov_returns": "Zheltkov returns to the door, his eyes bright; Vasily sits and Nikolai waits with his hat",
    "37_vera_night": "A moonlit bedroom: Vera lies turned to the wall while her husband sits beside the bed",
    "38_newspaper_garden": "Vera in the garden holding a newspaper, autumn flowers and the sea behind her",
    "39_letter_reading": "Vera sits by a window in the evening sun reading a letter, the postman leaving through the garden",
    "40_vera_husband": "In the study Vera, her eyes red, gives the letter to her husband Prince Vasily",
    "41_landlady_hall": "In a narrow hall the stout landlady in silver spectacles talks to Vera, who sits on a chair in her hat and gloves",
    "42_zheltkov_dead": "A candlelit room with an icon on which the bracelet hangs; Vera lays a red rose by the serene sleeper on the table",
    "44_acacia_weeping": "A night garden: Vera in tears embraces an acacia while the lit window shows Jenny playing the piano",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_storm_coast": [[0.16, 0.4], [0.4, 0.62], [0.82, 0.45]], "02_september_calm": [[0.47, 0.62], [0.35, 0.2], [0.78, 0.5]], "03_garden_flowers": [[0.62, 0.7], [0.74, 0.88], [0.25, 0.8]],
    "04_sisters_meet": [[0.72, 0.65], [0.35, 0.7], [0.55, 0.62]], "05_cliff_bench": [[0.35, 0.7], [0.75, 0.4], [0.55, 0.62]], "05b_uchkosh_rock": [[0.47, 0.72], [0.65, 0.7], [0.3, 0.4]],
    "06_notebook": [[0.5, 0.62], [0.4, 0.5], [0.62, 0.6]], "08_luka_fish": [[0.5, 0.82], [0.38, 0.62], [0.7, 0.68]], "09_guests_arrive": [[0.66, 0.62], [0.4, 0.6], [0.82, 0.65]],
    "15_bracelet_box": [[0.5, 0.76], [0.2, 0.6], [0.8, 0.8]], "20_album_telegraphist": [[0.25, 0.5], [0.7, 0.4], [0.7, 0.65]], "24_night_path": [[0.58, 0.68], [0.22, 0.78], [0.82, 0.7]],
    "32_gendarme_finger": [[0.55, 0.3], [0.5, 0.65], [0.16, 0.72]], "33_staircase": [[0.37, 0.75], [0.65, 0.45], [0.2, 0.8]], "35_zheltkov_plea": [[0.35, 0.35], [0.75, 0.7], [0.55, 0.6]],
    "37_vera_night": [[0.42, 0.7], [0.75, 0.3], [0.65, 0.75]], "42_zheltkov_dead": [[0.5, 0.78], [0.5, 0.3], [0.7, 0.8]], "44_acacia_weeping": [[0.55, 0.7], [0.2, 0.5], [0.8, 0.8]],
})
FX = {"01_storm_coast": "rain", "10_anosov_soldiers": "snow", "28b_greatcoat_rain": "rain", "12_dinner_table": "flicker", "14_dasha_study": "flicker", "15_bracelet_box": "flicker",
      "19_album": "flicker", "21_terrace_night": "flicker", "31_family_council": "flicker", "34_zheltkov_room": "flicker", "35_zheltkov_plea": "flicker", "42_zheltkov_dead": "flicker",
      "37_vera_night": "flicker", "40_vera_husband": "flicker", "44_acacia_weeping": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org (a copy of the lib.ru text after “Selected Works”, Moscow, 1985), compared word for word with lib.ru; one stray stress mark was removed, "
          "the editors’ notes were left out and the Beethoven epigraph is given in its usual form. Kuprin’s chapters are numbered 1-13; their titles were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (копия текста lib.ru по изданию «Избранные сочинения», М., 1985), сверенный слово в слово с lib.ru; убран один лишний знак ударения, "
          "примечания составителей опущены, эпиграф из Бетховена приведён в обычном виде. Главы у Куприна пронумерованы 1-13; названия глав сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("The_Garnet_Bracelet_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_storm_coast", "II": "03_garden_flowers", "III": "05_cliff_bench", "IV": "09_guests_arrive", "V": "15_bracelet_box", "VI": "19_album", "VII": "21_terrace_night",
       "VIII": "24_night_path", "IX": "31_family_council", "X": "34_zheltkov_room", "XI": "39_letter_reading", "XII": "41_landlady_hall", "XIII": "44_acacia_weeping"}
FIGS = [fig("08_luka_fish", "The sea-cock", "Морской петух"), fig("11_anosov_pugs", "The commandant and his pugs", "Комендант и его мопсы"), fig("12_dinner_table", "The name-day dinner", "Именинный обед"),
        fig("20_album_telegraphist", "The album", "Альбом князя Василия"), fig("22_bucharest_soldiers", "Bucharest", "Бухарест"), fig("27_railway_ensign", "The goods train", "Товарный поезд"),
        fig("28b_greatcoat_rain", "The captain and Vishnyakov", "Капитан и Вишняков"), fig("32_gendarme_finger", "The gendarme colonel’s finger", "Палец жандармского полковника"),
        fig("33_staircase", "The staircase", "Лестница"), fig("35_zheltkov_plea", "“I love your wife”", "«Я люблю вашу жену»"), fig("37_vera_night", "“This man will kill himself”", "«Этот человек убьёт себя»"),
        fig("38_newspaper_garden", "The newspaper", "Газета")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "the-garnet-bracelet",
    "prefix": "The_Garnet_Bracelet",
    "lang": "en",
    "title": "The Garnet Bracelet",
    "author": "Alexander Kuprin",
    "author_ru": "Александр Куприн",
    "year": 1911,
    "title_original": "Гранатовый браслет",
    "publication_note": "written in 1910 and first published in 1911 in the almanac «Земля»; based on a real story of a petty telegraph official and a lady of Petersburg society",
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
        ["name-day", "the feast of the saint whose name a person bears; in Russia it was celebrated much like a birthday. Vera’s is on 17 September."],
        ["marshal of nobility", "the elected head of the nobility of a province or district, a leading local office; Prince Vasily Shein holds it."],
        ["garnet", "a deep-red stone. The rare green garnet in the middle of the bracelet is, as the letter says, an old family tradition: it gives women foresight and guards men from violent death."],
        ["sea-cock", "a gurnard, a Black Sea fish with a bony head, bright fins and blue fan-like wings."],
        ["vint, poker", "card games. At the Sheins’ the counters are shared out equally, so that Vera and Anna cannot ruin themselves."],
        ["Smolny Institute", "the St Petersburg boarding school for girls of noble families, where Jenny Reuter and Vera studied."],
        ["Shipka and Plevna", "famous battles of the Russo-Turkish war of 1877-78, in which Anosov fought; Skobelev was one of its heroes."],
        ["bashi-bazouks", "Turkish irregular soldiers, known for their cruelty."],
        ["Red Cap", "a city messenger, called so for his red cap; he delivers the bracelet."],
        ["pani, pan", "Polish ‘madam’ and ‘sir’: Zheltkov’s landlady is Polish, so she speaks in this way."],
        ["Pe Pe Zhe", "the telegraphist’s initials as Prince Vasily makes them up in his album (P. P. Zh.); the real ones, G. S. Zh., are Zheltkov’s."],
        ["Beethoven’s Sonata No. 2", "Piano Sonata in A major, op. 2 no. 2. Its slow movement, Largo appassionato, is the music of the last chapter. Zheltkov’s letter calls it ‘D major’, a slip the author left uncorrected."],
        ["verst", "an old Russian measure of distance, about a kilometre."]],
    "thumb_art": "15_bracelet_box",
    "thumb_position": "50% 65%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#2a0f1c", "#17090f"],
    "summary": "On Princess Vera’s name-day a small parcel arrives: an old gold bracelet set with five garnets and a green stone, from a man who has loved her in silence for eight years. A short, glowing tragedy about a love that asked for nothing.",
    "site_description": "On the seventeenth of September, Princess Vera Shein’s name-day, her sister Anna brings her an old notebook and the guests gather at the seaside villa: the husband, the brother, the old General Anosov who tells of love as he has never found it. In the middle of the party a maid brings a small parcel. Inside is a gold bracelet set with five blood-red garnets and a green stone, and a letter from a petty official, G. S. Zheltkov, who has written to Vera for years and never once asked for an answer. The family decides to put an end to it. What follows, the visit to Zheltkov’s lodging, the newspaper, the last letter and a sonata by Beethoven, is one of the most moving love stories in Russian literature.",
    "tags": ["Kuprin", "Alexander Kuprin", "The Garnet Bracelet", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "love story", "public domain", "English audiobook"],
    "hashtags": "#Kuprin #audiobook #classicliterature #russianliterature #lovestory #publicdomain",
    "episodes": [
        {"title": "The Name-Day", "from_part": "I", "to_part": "VII", "thumb_art": "15_bracelet_box",
         "blurb": "A stormy August gives way to a golden September. At the seaside villa Princess Vera’s name-day is kept, the guests come, General Anosov tells his stories, and in the middle of the evening a small parcel arrives.",
         "title_ru": "Именины",
         "blurb_ru": "После штормового августа наступает золотой сентябрь. На морской даче празднуют именины княгини Веры, съезжаются гости, генерал Аносов рассказывает свои истории, и посреди вечера приносят маленькую посылку."},
        {"title": "Hallowed Be Thy Name", "from_part": "VIII", "to_part": "XIII", "thumb_art": "35_zheltkov_plea",
         "blurb": "On the dark road the old general speaks of love. The next day Vera’s husband and brother climb the stairs to Zheltkov’s lodging, and what follows ends with a letter and a sonata.",
         "title_ru": "Да святится имя Твоё",
         "blurb_ru": "На тёмной дороге старый генерал говорит о любви. На следующий день муж и брат Веры поднимаются по лестнице к Желткову, и всё заканчивается письмом и сонатой."}],
    "ru": {
        "title": "Гранатовый браслет",
        "author": "Александр Куприн",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1911 года (написана в 1910-м). Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "В день именин княгини Веры Шеиной, 17 сентября, на морскую дачу съезжаются гости: муж, брат, старый генерал Аносов, который рассказывает о любви, какой он так и не встретил. Посреди вечера горничная приносит маленькую посылку: золотой браслет с пятью кроваво-красными гранатами и зелёным камнем и письмо мелкого чиновника Г. С. Ж., который годами пишет Вере и ни разу не просил ответа. Семья решает положить этому конец. Дальнейшее, визит к Желткову, газета, последнее письмо и соната Бетховена, составляет одну из самых трогательных историй о любви в русской литературе.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Куприн #аудиокнига #русскаяклассика #любовь #общественноедостояние",
        "tags": ["Куприн", "Александр Куприн", "Гранатовый браслет", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "о любви", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")

#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII"]
EN = ["Z. on the Rhine", "The Commers", "A Morning Serenade", "The Ruin", "A Chameleon", "The Arbour", "Three Days in the Hills", "Gagin’s Story", "Wings", "The Boat",
      "Asya’s Questions", "A Word of Honour", "The Note", "Gagin’s Confession", "Frau Louise’s Staircase", "The Meeting", "Madman!", "The Search", "The Stone Cross",
      "Till Tomorrow", "Gone", "A Sprig of Geranium"]
RU = ["Городок З. на Рейне", "Коммерш", "Утренняя серенада", "Развалина", "Хамелеон", "Беседка", "Три дня в горах", "Рассказ Гагина", "Крылья", "Лодка",
      "Вопросы Аси", "Честное слово", "Записка", "Признание Гагина", "Лестница фрау Луизы", "Свидание", "Безумец!", "Поиски", "Каменный крест",
      "До завтра", "Уехали", "Веточка гераниума"]

ALT = {
    "01_traveller": "A young man with a travelling bag and stick stands in a German market square, half-timbered houses and townsfolk strolling behind him",
    "02_town_moonlight": "A small German town by the Rhine under a full moon, a Gothic steeple with a golden cock, lit windows, two fair-haired girls strolling and a young man in the foreground",
    "03_ash_bench": "The narrator sits on a stone bench under a great ash-tree with a little Madonna in its branches, boys at an overturned boat and sailing boats on the Rhine at sunset",
    "04_commers": "A students’ commers in an inn garden: students in green and blue jackets and little caps at tables under flags, a bulldog beneath a table, onlookers at the fence",
    "05_meeting": "At the garden fence in the evening the narrator meets Gagin in a cap and a girl in a straw hat that hides her face, onlookers and a fence behind them",
    "06_vineyard_house": "A steep vineyard path at sunset: Gagin leads the narrator and a girl in a straw hat up to a white house with slanting black beams, the Rhine silver below",
    "07_supper_terrace": "Supper on the hilltop at dusk: Gagin and the narrator at a table with milk, berries and a lamp, Asya standing, the landlady carrying a tray, the moonlit Rhine and town behind",
    "08_moon_column": "A ferry at night: the old ferryman rows the narrator across the Rhine, a golden pillar of moonlight on the water and two small figures waving on the bank",
    "09_morning_garden": "Early morning in a garden: the narrator and Gagin in a round hat on a bench with coffee, larks in a bright sky",
    "10_ruin_path": "A wooded valley with a brook, a tall cracked tower on a crag, and a girl in a straw hat perched on the wall above the abyss, Gagin and the narrator coming up the path",
    "11_beer_stall": "In the courtyard of the ruin Gagin and the narrator drink beer on a bench, an old woman knits in a wooden booth, and Asya in a muslin scarf sits on the high wall",
    "12_the_new_role": "At dinner Asya sits very primly in her best gown with gloves and a glass of water between Gagin and the narrator",
    "13_frau_louise_house": "At dusk in a narrow lane a tall hunched house like a bird, a lit window on the third floor where Asya leans out tossing a sprig of geranium, Gagin and the narrator below",
    "14_asya_sewing": "Asya sits quietly at the window sewing at an embroidery frame in a simple dress while Gagin in his round hat and the narrator stand by",
    "15_oak_sketch": "In a sunny valley Gagin sits on a stone sketching an old hollow oak while the narrator lies on the grass with a book",
    "16_asya_reading": "Asya reads a book at a table with her head in her hands and her fingers in her hair; the narrator comes up to her; a bookcase behind",
    "17_arbour_overheard": "At twilight the narrator, behind a broken fence, sees Asya sobbing in Gagin’s arms inside an arbour of acacias",
    "18_hills_walk": "The narrator with a knapsack walks a country road among apple trees, a village church, a mill and grey basalt hills",
    "19_ash_bench_talk": "The narrator and Gagin sit on the bench under the ash-tree at sunset, the town and a steamer on the Rhine beyond, as Gagin begins his story",
    "20_father_house": "In a dim old study with candles lit by day Gagin’s grey father sits in a high armchair, a little black-haired girl hides behind it, and the young Gagin stands by the door",
    "21_deathbed": "The dying father lies in bed under an icon, his son bending over him, the old valet Yakov bringing in the trembling girl Asya with a candle",
    "22_tatyana_church": "In a village church Tatyana in a dark kerchief and yellow shawl prays in profile at a window, peasants with candles and a small boy looking on",
    "23_boarding_school": "A classroom in a girls’ boarding school: Asya stands at her desk among the other pupils while the bearded teacher of Scripture looks on",
    "24_vineyard_return": "Asya and the narrator sit on a broad stone slab among the vines above the Rhine, a steamer on the river and Gagin at the white house on the hill",
    "25_pilgrims": "Asya and the narrator on the slab listen as a long procession of pilgrims with crosses and banners winds along the road far below",
    "26_waltz": "In a small bright room Gagin plays the piano while Asya and the narrator waltz",
    "27_boat_night": "A boat drifts down the Rhine under a sky full of stars, the ferryman dozing over his oars, the narrator leaning on the side, a nightingale on a bush on the bank",
    "28_road_to_house": "The narrator walks briskly along a country road in the morning towards the little white house on the hill",
    "29_gagin_painting": "Gagin, dishevelled and with a palette, attacks his canvas on an easel while Asya sits sadly beside the narrator",
    "30_asya_doorway": "In the evening Asya stands pale in the lit doorway of the house, her hand raised, while the narrator waits outside",
    "31_note_boy": "On a sunny street a small boy hands the narrator a folded note",
    "32_gagin_enters": "The narrator sits with Asya’s note in his room, a clock on the wall, as Gagin, gloomy, appears in the doorway with his hat",
    "33_asya_fever": "At night Asya lies feverish and in tears on a bed while Gagin sits beside her with a candle and the old landlady looks in at the door",
    "34_note_shown": "Gagin sits with his hands fallen on his knees, amazed, after reading Asya’s note, the narrator opposite him",
    "35_hanchen_garden": "In a skittle garden elderly Germans play skittles, the tearful maid Hanchen huddles in a corner, and the narrator sits with a mug of beer beside a stout red-faced citizen",
    "36_louise_stairs": "On a dark staircase Frau Louise with a sly smile leads the narrator up by a bony hand, a faint light from a tiny window",
    "37_meeting_room": "In a dim little room Asya, wrapped in a long shawl, sits on a chair by the window with her head turned away, like a frightened bird, the narrator standing near",
    "38_eyes": "In lamplight Asya raises her eyes to the narrator, who bends to kiss her hand",
    "39_reproach": "The narrator paces the room reproaching her while Asya sinks on a chair, the shawl fallen to the floor",
    "40_kneeling": "Asya on her knees with her face in her hands, sobbing, as the narrator rushes to her",
    "41_field_night": "Under the stars the narrator strides furiously across dark fields, the lights of the town behind him",
    "42_gagin_waiting": "At night Gagin comes out with a lantern to meet the narrator before the lit white house among the vines",
    "43_night_search": "On the dark bank of the Rhine the narrator runs calling; a white figure seems to glimmer by an old stone cross",
    "44_window_gagin": "At night Gagin’s head appears at a half-opened ground-floor window of the white house, a light burning in Asya’s window above, the narrator below",
    "45_empty_house": "In the morning the white house stands with every window and the door open, scraps of paper on the threshold, a maid with a broom, the narrator before it",
    "46_louise_note": "Frau Louise smiles from the third-floor window of the hunched house and beckons to the narrator in the lane",
    "47_steamer": "A steamer casts off on the Rhine, the narrator at the rail looking back at a bench where Hanchen sits with a young man, and the old ash-tree with its little Madonna on the far bank",
    "48_geranium": "An old man by lamplight at his desk holds a dried sprig of geranium, a few small notes before him, and in a glow beside him the girl Asya bent over a low wooden chair",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_traveller": [[0.18, 0.5], [0.6, 0.62], [0.35, 0.3]], "02_town_moonlight": [[0.5, 0.35], [0.3, 0.65], [0.72, 0.6]], "03_ash_bench": [[0.2, 0.7], [0.7, 0.45], [0.35, 0.5]],
    "04_commers": [[0.5, 0.7], [0.25, 0.3], [0.82, 0.7]], "05_meeting": [[0.4, 0.6], [0.7, 0.65], [0.55, 0.3]], "06_vineyard_house": [[0.8, 0.3], [0.45, 0.7], [0.6, 0.6]],
    "07_supper_terrace": [[0.5, 0.78], [0.25, 0.7], [0.72, 0.65]], "08_moon_column": [[0.5, 0.82], [0.1, 0.62], [0.82, 0.8]], "09_morning_garden": [[0.5, 0.7], [0.62, 0.55], [0.25, 0.3]],
    "10_ruin_path": [[0.72, 0.4], [0.4, 0.75], [0.55, 0.65]], "11_beer_stall": [[0.72, 0.45], [0.35, 0.7], [0.78, 0.7]], "12_the_new_role": [[0.5, 0.72], [0.25, 0.7], [0.75, 0.7]],
    "13_frau_louise_house": [[0.5, 0.4], [0.3, 0.75], [0.7, 0.7]], "14_asya_sewing": [[0.3, 0.72], [0.7, 0.65], [0.5, 0.3]], "15_oak_sketch": [[0.35, 0.75], [0.75, 0.6], [0.55, 0.85]],
    "16_asya_reading": [[0.35, 0.65], [0.7, 0.65], [0.15, 0.3]], "17_arbour_overheard": [[0.5, 0.65], [0.15, 0.75], [0.8, 0.5]], "18_hills_walk": [[0.42, 0.65], [0.8, 0.5], [0.3, 0.3]],
    "19_ash_bench_talk": [[0.45, 0.72], [0.15, 0.3], [0.8, 0.6]], "20_father_house": [[0.48, 0.68], [0.28, 0.35], [0.76, 0.7]], "21_deathbed": [[0.38, 0.65], [0.72, 0.65], [0.85, 0.3]],
    "22_tatyana_church": [[0.5, 0.45], [0.2, 0.85], [0.8, 0.85]], "23_boarding_school": [[0.33, 0.65], [0.75, 0.55], [0.5, 0.25]], "24_vineyard_return": [[0.38, 0.75], [0.82, 0.4], [0.6, 0.55]],
    "25_pilgrims": [[0.42, 0.72], [0.55, 0.6], [0.85, 0.3]], "26_waltz": [[0.6, 0.7], [0.2, 0.65], [0.85, 0.3]], "27_boat_night": [[0.5, 0.75], [0.2, 0.62], [0.87, 0.8]],
    "28_road_to_house": [[0.4, 0.65], [0.78, 0.5], [0.2, 0.3]], "29_gagin_painting": [[0.35, 0.65], [0.75, 0.7], [0.1, 0.4]], "30_asya_doorway": [[0.5, 0.65], [0.2, 0.75], [0.5, 0.3]],
    "31_note_boy": [[0.45, 0.7], [0.6, 0.78], [0.2, 0.3]], "32_gagin_enters": [[0.3, 0.7], [0.78, 0.7], [0.48, 0.25]], "33_asya_fever": [[0.38, 0.72], [0.62, 0.7], [0.87, 0.65]],
    "34_note_shown": [[0.33, 0.7], [0.67, 0.7], [0.5, 0.78]], "35_hanchen_garden": [[0.85, 0.82], [0.38, 0.75], [0.6, 0.65]], "36_louise_stairs": [[0.7, 0.5], [0.3, 0.7], [0.75, 0.3]],
    "37_meeting_room": [[0.25, 0.7], [0.65, 0.65], [0.2, 0.3]], "38_eyes": [[0.5, 0.6], [0.35, 0.55], [0.65, 0.55]], "39_reproach": [[0.7, 0.55], [0.28, 0.7], [0.5, 0.6]],
    "40_kneeling": [[0.4, 0.7], [0.7, 0.62], [0.5, 0.55]], "41_field_night": [[0.42, 0.65], [0.15, 0.2], [0.85, 0.55]], "42_gagin_waiting": [[0.3, 0.75], [0.75, 0.5], [0.1, 0.8]],
    "43_night_search": [[0.35, 0.68], [0.7, 0.75], [0.8, 0.2]], "44_window_gagin": [[0.38, 0.68], [0.28, 0.25], [0.75, 0.6]], "45_empty_house": [[0.55, 0.65], [0.26, 0.75], [0.78, 0.75]],
    "46_louise_note": [[0.5, 0.5], [0.25, 0.75], [0.5, 0.2]], "47_steamer": [[0.62, 0.65], [0.15, 0.85], [0.17, 0.5]], "48_geranium": [[0.48, 0.7], [0.78, 0.7], [0.3, 0.3]],
})
FX = {n: "flicker" for n in ("20_father_house", "21_deathbed", "22_tatyana_church", "33_asya_fever", "36_louise_stairs", "38_eyes", "39_reproach", "40_kneeling", "42_gagin_waiting",
                             "44_window_gagin", "48_geranium", "07_supper_terrace", "30_asya_doorway")}

SRC_EN = ("Russian text from ru.wikisource.org (a copy of the text of turgenev.org.ru), compared word for word with az.lib.ru; two missing opening brackets, a doubled full stop, "
          "a stray stress mark and two doubled dashes of the Wikisource copy were corrected and the editors’ notes left out. Turgenev’s chapters are numbered I-XXII as published; "
          "their titles were made for this edition. The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (копия текста сайта turgenev.org.ru), сверенный слово в слово с az.lib.ru; исправлены две пропущенные открывающие скобки, двойная точка, "
          "лишний знак ударения и два двойных тире викитечной копии, примечания составителей опущены. Главы у Тургенева пронумерованы I-XXII; названия глав сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("Asya_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "02_town_moonlight", "II": "05_meeting", "III": "09_morning_garden", "IV": "10_ruin_path", "V": "14_asya_sewing", "VI": "17_arbour_overheard", "VII": "18_hills_walk",
       "VIII": "19_ash_bench_talk", "IX": "25_pilgrims", "X": "27_boat_night", "XI": "29_gagin_painting", "XII": "30_asya_doorway", "XIII": "31_note_boy", "XIV": "33_asya_fever",
       "XV": "35_hanchen_garden", "XVI": "38_eyes", "XVII": "41_field_night", "XVIII": "42_gagin_waiting", "XIX": "43_night_search", "XX": "44_window_gagin", "XXI": "45_empty_house",
       "XXII": "48_geranium"}
FIGS = [fig("03_ash_bench", "The ash-tree and the Madonna", "Ясень с мадонной"), fig("04_commers", "The commers", "Коммерш"), fig("07_supper_terrace", "Supper above the Rhine", "Ужин над Рейном"),
        fig("11_beer_stall", "At the ruin", "У развалины"), fig("13_frau_louise_house", "Frau Louise’s house", "Дом фрау Луизы"), fig("21_deathbed", "“I bequeath to you my daughter”", "«Завещаю тебе мою дочь»"),
        fig("23_boarding_school", "“Flattery and cowardice”", "«Лесть и трусость»"), fig("26_waltz", "A waltz of Lanner’s", "Вальс Ланнера"),
        fig("37_meeting_room", "The little room", "Комната фрау Луизы"), fig("46_louise_note", "Frau Louise at the window", "Фрау Луизе у окна"), fig("47_steamer", "The steamer for Cologne", "Пароход на Кельн")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "asya",
    "prefix": "Asya",
    "lang": "en",
    "title": "Asya",
    "author": "Ivan Turgenev",
    "author_ru": "Иван Тургенев",
    "year": 1858,
    "title_original": "Ася",
    "publication_note": "written in 1857 and first published in the magazine «Современник», 1858, no. 1, as «Ася. Рассказ Н. Н.» (“Asya. A story told by N. N.”)",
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
        ["N. N.", "the narrator is never named: Russian writers used the initials N. N. for ‘a certain person’. He tells the story as a middle-aged man looking back twenty years."],
        ["commers", "(German Kommers) a student’s drinking feast of a Landsmannschaft, a regional student fraternity; the students wear traditional caps and sing Gaudeamus and the ‘Landesvater’."],
        ["Hundsrück", "the Hunsrück, a range of low wooded hills west of the Rhine, where the narrator goes walking."],
        ["Gretchen", "Goethe’s Margarete in ‘Faust’, the type of the simple German girl; the word rises to the narrator’s lips on a June evening."],
        ["Green Vault", "the treasury of the Saxon kings in Dresden, a famous collection of jewels and curiosities that bored the young narrator."],
        ["Lorelei", "a rock on the Rhine and the legend of a maiden who lured sailors to their deaths; in the version Asya tells she threw herself into the river for love."],
        ["Hermann and Dorothea", "Goethe’s verse idyll of 1797, about a German village boy and a refugee girl; the narrator reads it aloud."],
        ["Onegin", "Pushkin’s novel in verse. Asya wants to be its heroine Tatyana and misquotes her lines about the nurse’s grave, saying ‘mother’."],
        ["Lanner", "Joseph Lanner (1801-43), a Viennese composer of waltzes, music of the narrator’s youth."],
        ["Galatea in the Farnesina", "Raphael’s fresco in the Villa Farnesina in Rome, the narrator’s comparison for Asya’s slender figure."],
        ["Van Dyck", "the round hat and loose blouse of Gagin are a painter’s fashion called after the Flemish painter Anthony van Dyck."],
        ["Anna Nikolayevna", "Asya’s full name with her patronymic: Anna, daughter of Nikolai. The narrator uses it when he is formal and awkward."],
        ["Fräulein Annette", "Asya’s name in German, as the boy gives it; Gagin’s and the narrator’s ‘Asya’ is a pet form of Anna."],
        ["junker school", "the cadet school for future officers; Gagin passes from it into a regiment of the Guards."],
        ["thaler", "a large German silver coin; the narrator gives one to the weeping maid Hanchen."],
        ["verst", "an old Russian measure of distance, about a kilometre."]],
    "thumb_art": "07_supper_terrace",
    "thumb_position": "50% 60%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#0c1030", "#080c26"],
    "summary": "On the Rhine a young Russian meets a brother and sister in a vineyard house on a hill. The girl, Asya, is wild, shy, proud and impossible to read, and he falls in love with her too late. A short, bright and bitter story about the word that was never said.",
    "site_description": "A summer in a little German town on the Rhine, some twenty years before the story is told. A young Russian traveller, nursing the wound of a trifling love affair, meets the easy-going painter Gagin and his ‘sister’ Asya, a seventeen-year-old who laughs and weeps for no reason, climbs ruined walls and plays one part after another. The days pass in walks, waltzes and long talk until Gagin tells her story, and Asya, frightened by her own feeling, asks the narrator a question he does not know how to answer. Turgenev’s most beloved novella is also one of his shortest: a story of youth, pride and a missed moment, ending with a sprig of dried geranium.",
    "tags": ["Turgenev", "Ivan Turgenev", "Asya", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "love story", "public domain", "English audiobook"],
    "hashtags": "#Turgenev #Asya #audiobook #classicliterature #russianliterature #lovestory #publicdomain",
    "episodes": [
        {"title": "The Vineyard House", "from_part": "I", "to_part": "VIII", "thumb_art": "06_vineyard_house",
         "blurb": "A young Russian settles in a little town on the Rhine, meets Gagin and his strange sister Asya, and spends his days with them among the vines and ruins, until Gagin tells him her history.",
         "title_ru": "Домик в винограднике",
         "blurb_ru": "Молодой русский селится в маленьком городке на Рейне, знакомится с Гагиным и его странной сестрой Асей и проводит с ними дни среди виноградников и развалин, пока Гагин не рассказывает ему её историю."},
        {"title": "The Unspoken Word", "from_part": "IX", "to_part": "XXII", "thumb_art": "37_meeting_room",
         "blurb": "Asya opens her heart, a note summons the narrator to a meeting in Frau Louise’s house, and a single word that he fails to say decides everything.",
         "title_ru": "Несказанное слово",
         "blurb_ru": "Ася открывается ему, записка зовёт рассказчика на свидание в дом фрау Луизы, и одно несказанное слово решает всё."}],
    "ru": {
        "title": "Ася",
        "author": "Иван Тургенев",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1857 года (впервые: «Современник», 1858). Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Лето в маленьком немецком городке на Рейне, лет за двадцать до того, как рассказана эта история. Молодой русский путешественник, залечивающий пустячную сердечную рану, знакомится с добродушным художником Гагиным и его «сестрой» Асей, семнадцатилетней девушкой, которая смеётся и плачет без причины, лазит по развалинам и каждый день играет новую роль. Дни проходят в прогулках, вальсах и долгих разговорах, пока Гагин не рассказывает её историю, а Ася, испуганная собственным чувством, не задаёт рассказчику вопрос, на который он не умеет ответить. Самая любимая повесть Тургенева одновременно одна из самых коротких: история о молодости, гордости и упущенной минуте, которая заканчивается засохшей веточкой гераниума.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Тургенев #Ася #аудиокнига #русскаяклассика #любовь #общественноедостояние",
        "tags": ["Тургенев", "Иван Тургенев", "Ася", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "о любви", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")

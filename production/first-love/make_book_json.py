#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII"]
EN = ["The Notebook", "Over the Fence", "The Princess’s Letter", "The Skein of Wool", "My Father Bows", "Dinner at Home", "Forfeits", "My Father", "My Passion", "Lushin’s Warning", "The Bacchantes",
      "The Leap", "The Horse", "The Riders", "The Page", "The Queen and the Fountain", "Night in the Garden", "The Cadet", "The Anonymous Letter", "Farewell", "The Riverbank", "Four Years Later"]
RU = ["Тетрадка", "За забором", "Письмо княгини", "Клубок шерсти", "Поклон отца", "Обед", "Фанты", "Отец", "Моя страсть", "Предостережение Лушина", "Вакханки",
      "Прыжок", "Лошадь", "Всадники", "Паж", "Королева и фонтан", "Ночь в саду", "Кадет", "Безымянное письмо", "Прощание", "На берегу реки", "Четыре года спустя"]

ALT = {
    "01_frame_room": "Past midnight in a lamplit room: the host, round Sergey Nikolayevich and the dark-haired Vladimir Petrovich with his notebook, a cigar smoking between them",
    "02_dacha_meadow": "A summer meadow near Moscow: a sixteen-year-old boy with a book and his pony, swifts in the sky and a bell tower beyond the trees",
    "03_wallpaper_wing": "The wooden manor with white columns and two low wings; the boy looks at the right-hand wing where the shutters have just been opened",
    "04_raspberry_girl": "In a clearing among raspberry bushes a girl in a pink striped dress and a white kerchief taps four young men on the forehead; the boy and a dark man watch over the fence",
    "05_mothers_letter": "The mother at her writing-desk with the princess’s grey letter and its brown seal; the boy waits by the door",
    "06_princess_parlour": "A shabby drawing-room: the plain old princess in an armchair with a broken arm, the grim old servant with a herring bone on a plate and the boy bowing",
    "07_wool_winding": "Zinaida winds red wool on a card while the boy holds the skein on his hands; sunlight through a white blind",
    "08_kitten_hussar": "The red-coated hussar Belovzorov has brought a striped kitten; Zinaida bends over it and the old princess looks on",
    "09_parents_table": "The family at table: the father, the mother and the boy with his nose in his plate while they talk about the new neighbours",
    "10_father_bows": "In the garden Zinaida with a book and a straw hat, and the boy’s father raising his grey hat to her",
    "11_the_dinner": "The dinner at the manor: the old princess eats heartily, Zinaida sits cold and proud in a blue gauze dress beside the father, the mother and the boy",
    "12_forfeits_game": "Zinaida stands on a chair holding a man’s hat while five men crowd round; the boy has just come in",
    "13_evening_games": "A riotous evening: Nirmatsky lies down as a pedestal for Zinaida’s statue, Maidanov declaims and the others laugh",
    "14_night_clouds": "A dark summer night: black clouds over the manor, the boy walking home from the lit wing",
    "15_lightning_window": "At his window the boy watches silent lightning flicker over the dark fields until morning",
    "16_father_bench": "On a garden bench the father draws in the sand with his riding whip while the boy tells him about the Zasyekins",
    "16b_hat_fence": "Behind the garden fence the father’s grey hat moves slowly along toward the little wing as the boy watches",
    "17_petition_door": "The boy copies the old princess’s petition while Zinaida’s pale face looks round a half-open door",
    "18_zinaida_circle": "Zinaida on the sofa among her admirers: the hussar, the poet, the doctor and the count, with the boy beside her",
    "18b_malevsky_chair": "Count Malevsky leans on the back of Zinaida’s chair and whispers in her ear while the boy glares",
    "19_ruined_greenhouse": "The boy sits on the broken wall of the stone greenhouse among nettles and white butterflies, listening to the bells",
    "20_grass_by_fence": "Zinaida sits pale on the grass and the boy kneels before her among the raspberry bushes",
    "22_lushin_warns": "Doctor Lushin warns the boy in the Zasyekins’ drawing-room",
    "22b_iced_water": "Zinaida with a glass of iced water faces Lushin while the old princess complains of her toothache",
    "23_bacchantes_tale": "Zinaida tells her tale of girls in a boat and the bacchantes on the bank, pictured in the frame above, while the company listens",
    "25_tears_and_hair": "Zinaida in tears at the edge of a table, the boy before her; a lock of his hair is wound round her finger",
    "26_greenhouse_leap": "The boy leaps from the high wall of the greenhouse; Zinaida stands below on the road with a pink parasol",
    "27_horse_plans": "Zinaida tells Belovzorov she wants a horse to gallop on; the old princess and the boy look on",
    "28_walk_meadow": "The boy walks the hills with a stick, a woodpecker peeping round a birch trunk",
    "29_riders_on_road": "The father and Zinaida ride side by side on a country road; Belovzorov follows and the boy takes off his cap",
    "30_lushin_walk": "Lushin and the boy walk in the Neskuchny Gardens, the doctor naming plants and flowers",
    "31_window_white": "At dusk Zinaida stands in white at her window; the boy sits on a bench under the elder bush; a grey cat creeps by",
    "32_rose_page": "In the garden Zinaida gives the boy a small red rose and makes him her page",
    "33_game_of_dreams": "At the game of dreams the embarrassed hussar tells of feeding his horse on carp; Zinaida listens",
    "34_queen_tale": "Zinaida tells of the queen’s ball and the fountain in the dark garden, shown in the frame above; the company listens",
    "34b_shown_the_door": "Zinaida points Count Malevsky to the door; he turns pale and Belovzorov rises",
    "35_night_garden_search": "In the dark garden the boy listens by the fence; a star falls and a pale shape seems to flit by",
    "36_malevsky_warns": "On the garden path the count grins and gives the boy his poisoned advice about watching at night",
    "37_knife_in_pocket": "In his room by lamplight the angry boy puts a new English penknife into his pocket",
    "38_fir_tree_watch": "Under the low branches of a fir at midnight the boy keeps watch by the fence and the acacia arbour",
    "39_father_in_cloak": "A man in a dark cloak and low hat tiptoes through the night garden; the boy crouches in the shadow",
    "40_cadet_swing": "The boy swings Zinaida’s young brother, a cadet in a stiff new uniform, on an old garden swing",
    "41_tears_zinaida": "The boy weeps in a corner of the garden and Zinaida comforts him",
    "42_philip_pantry": "In the pantry the young butler Philip, guitar in hand, whispers the household’s news to the boy",
    "43_father_malevsky": "In the hall the father leads Count Malevsky to the door; the old footman looks on",
    "44_farewell_kiss": "In a black dress Zinaida takes the boy’s head in her hands and kisses him goodbye by the window",
    "45_boulevard_lushin": "On a Moscow boulevard under the lindens the boy meets Lushin, who looks him over",
    "46_ride_with_father": "The father on his tall chestnut horse and the boy on his shaggy pony ride along the Moskva River",
    "47_cottage_window": "At the open window of a small wooden house the father stands with his back turned, speaking to a woman half hidden by a curtain; the boy peeps round the corner",
    "48_river_logs": "In the drizzle the boy holds two horses by a pile of old logs on the river bank and cries",
    "49_desk_and_dream": "At night the boy sits at his desk; in a dream bubble stand dark shapes of a man and a woman",
    "50_theatre_maidanov": "In a theatre foyer four years later Maidanov tells the boy, now a young man, that Madame Dolskaya is in town",
    "51_demut_hotel": "Outside the Demut Hotel the young man learns from the porter that she has died",
    "52_old_woman_death": "A poor old woman dies in a candlelit room; the young man stands by her bed and remembers Zinaida",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_frame_room": [[0.5, 0.6], [0.27, 0.6], [0.74, 0.6]], "04_raspberry_girl": [[0.5, 0.6], [0.1, 0.65], [0.5, 0.35]], "05_mothers_letter": [[0.33, 0.62], [0.7, 0.4], [0.68, 0.7]],
    "07_wool_winding": [[0.5, 0.65], [0.3, 0.55], [0.7, 0.55]], "08_kitten_hussar": [[0.5, 0.75], [0.74, 0.6], [0.2, 0.6]], "10_father_bows": [[0.5, 0.55], [0.63, 0.6], [0.35, 0.65]],
    "12_forfeits_game": [[0.5, 0.45], [0.25, 0.65], [0.75, 0.65]], "13_evening_games": [[0.5, 0.6], [0.55, 0.45], [0.2, 0.7]], "15_lightning_window": [[0.4, 0.3], [0.72, 0.6], [0.5, 0.5]],
    "16b_hat_fence": [[0.4, 0.78], [0.18, 0.7], [0.7, 0.6]], "19_ruined_greenhouse": [[0.62, 0.5], [0.6, 0.35], [0.25, 0.7]], "23_bacchantes_tale": [[0.69, 0.3], [0.35, 0.65], [0.8, 0.7]],
    "26_greenhouse_leap": [[0.56, 0.4], [0.74, 0.65], [0.35, 0.7]], "29_riders_on_road": [[0.5, 0.6], [0.7, 0.55], [0.17, 0.8]], "34_queen_tale": [[0.3, 0.3], [0.67, 0.65], [0.4, 0.65]],
    "35_night_garden_search": [[0.57, 0.7], [0.25, 0.2], [0.33, 0.75]], "39_father_in_cloak": [[0.56, 0.62], [0.24, 0.9], [0.8, 0.5]], "47_cottage_window": [[0.4, 0.55], [0.58, 0.7], [0.9, 0.85]],
    "48_river_logs": [[0.45, 0.7], [0.7, 0.6], [0.45, 0.4]], "49_desk_and_dream": [[0.7, 0.2], [0.4, 0.65], [0.65, 0.75]], "52_old_woman_death": [[0.56, 0.6], [0.25, 0.4], [0.33, 0.8]],
})
FX = {"15_lightning_window": "flicker", "48_river_logs": "rain", "01_frame_room": "flicker", "09_parents_table": "flicker", "12_forfeits_game": "flicker", "13_evening_games": "flicker",
      "23_bacchantes_tale": "flicker", "34_queen_tale": "flicker", "37_knife_in_pocket": "flicker", "42_philip_pantry": "flicker", "49_desk_and_dream": "flicker", "52_old_woman_death": "flicker",
      "38_fir_tree_watch": "flicker", "33_game_of_dreams": "flicker", "11_the_dinner": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org (chapters I-XXII of “First Love”, a copy of the ilibrary.ru text), compared word for word with az.lib.ru; "
          "the editors’ footnotes (translations of the French phrases) were left out and six obvious scan errors were corrected. The chapter numbers are Turgenev’s; their titles were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (главы I-XXII «Первой любви», копия текста ilibrary.ru), сверенный слово в слово с az.lib.ru; примечания составителей "
          "(переводы французских фраз) опущены, исправлены шесть явных опечаток. Номера глав авторские; названия глав сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("First_Love_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_frame_room", "II": "04_raspberry_girl", "III": "05_mothers_letter", "IV": "07_wool_winding", "V": "10_father_bows", "VI": "11_the_dinner", "VII": "12_forfeits_game",
       "VIII": "16_father_bench", "IX": "20_grass_by_fence", "X": "22_lushin_warns", "XI": "23_bacchantes_tale", "XII": "26_greenhouse_leap", "XIII": "27_horse_plans", "XIV": "29_riders_on_road",
       "XV": "32_rose_page", "XVI": "34_queen_tale", "XVII": "39_father_in_cloak", "XVIII": "40_cadet_swing", "XIX": "42_philip_pantry", "XX": "44_farewell_kiss", "XXI": "48_river_logs",
       "XXII": "52_old_woman_death"}
FIGS = [fig("03_wallpaper_wing", "The wing with the wallpaper press", "Флигель с обойной фабрикой"), fig("08_kitten_hussar", "The kitten", "Котёнок"),
        fig("13_evening_games", "A statue on a pedestal", "Статуя на пьедестале"), fig("15_lightning_window", "A night of silent lightning", "Ночь с немыми молниями"),
        fig("18_zinaida_circle", "Zinaida and her admirers", "Зинаида и её поклонники"), fig("19_ruined_greenhouse", "The ruined greenhouse", "Развалины оранжереи"),
        fig("25_tears_and_hair", "A lock of hair", "Прядь волос"), fig("34b_shown_the_door", "“I ask you to leave”", "«Прошу вас удалиться»"), fig("37_knife_in_pocket", "The penknife", "Ножик"),
        fig("43_father_malevsky", "The count is shown out", "Граф выпровожен"), fig("46_ride_with_father", "Riding with father", "Верхом с отцом"), fig("49_desk_and_dream", "The dream", "Сон"),
        fig("50_theatre_maidanov", "Four years later", "Четыре года спустя")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "first-love",
    "prefix": "First_Love",
    "lang": "en",
    "title": "First Love",
    "author": "Ivan Turgenev",
    "author_ru": "Иван Тургенев",
    "year": 1860,
    "title_original": "Первая любовь",
    "publication_note": "first published in 1860 in the Moscow journal «Библиотека для чтения» (Library for Reading), dedicated to P. V. Annenkov",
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
        ["Neskuchny", "the Neskuchny Gardens, a country estate with an old park on the bank of the Moskva River, then on the edge of Moscow; the Kaluga Gate was one of the old toll gates of the city."],
        ["St Nicholas’s day", "9 May (old style), the spring feast of St Nicholas, when the family moved out of town to the country house."],
        ["Kaidanov", "the author of a once-famous textbook of world history for schools; the boy is supposed to be reading it for his university examination."],
        ["princess, “Serene Highness”", "an old Russian princely title that often belonged to families without money or power; the poor Princess Zasyekina lives on it and on her lawsuits."],
        ["forfeits (fanty)", "a parlour game in which players give up small pledges and then redeem them by performing penalties: kissing a hand, acting a statue, telling a secret."],
        ["comme il faut, une femme capable de tout, avec sa mine de grisette", "French phrases of the gentry: ‘as it should be’, ‘a woman capable of anything’, ‘with her air of a little seamstress’."],
        ["monsieur Voldemar", "Zinaida’s French-flavoured form of the boy’s name, Vladimir; later, as her ‘page’, he becomes Volodya."],
        ["‘On the Hills of Georgia’", "a short poem by Pushkin (1829) whose last line says the heart burns and loves ‘because it cannot help but love’; Zinaida asks the boy to read it."],
        ["Cleopatra and Antony", "Cleopatra sailed to meet Mark Antony on a ship with a gilded stern and purple sails; Antony was over forty."],
        ["Polonius", "in Hamlet the old counsellor agrees that the same cloud looks like a camel, a weasel and a whale; so do the guests here."],
        ["Malek-Adel and Mathilde", "the hero and heroine of a French novel by Madame Cottin that was long popular in Russia: the brave Saracen carries off the beloved."],
        ["Aleko", "the young hero of Pushkin’s poem ‘The Gypsies’, who kills his unfaithful gypsy wife and her lover; the boy dreams of such revenge."],
        ["Othello", "Shakespeare’s jealous husband; the author uses the name for the boy in the garden with his knife."],
        ["Iverskaya Gate", "a gate of old Moscow’s Kitay-gorod beside the Iverskaya chapel, where scriveners and petty lawyers used to wait for clients."],
        ["sazhen", "an old Russian measure of length, 2.13 metres; the wall of the greenhouse is about two sazhens high."],
        ["hussar, dolman, mentik", "a light-cavalry officer in a braided jacket (the mentik is the short fur-trimmed jacket worn hanging from one shoulder)."],
        ["kazachok", "a lively Cossack-style squatting dance."],
        ["Journal des Débats", "a famous Paris daily; the father reads its feuilleton aloud to his wife in French."],
        ["Arbat", "an old street and quarter of Moscow where the family has a town house."],
        ["Demut Hotel", "a well-known hotel on the Moika embankment in St Petersburg."]],
    "thumb_art": "32_rose_page",
    "thumb_position": "50% 55%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#30163a", "#1a0c18"],
    "summary": "In the summer of 1833 a sixteen-year-old boy falls in love with the young princess next door. A short, shining and painful story about the first great love, and about what the boy was not meant to see.",
    "site_description": "A forty-year-old man reads his friends a notebook. In the summer of 1833 he was sixteen, living with his parents at a country house near Moscow, when a poor princess and her twenty-one-year-old daughter Zinaida moved into the little wing next door. Zinaida keeps a court of admirers, a hussar, a poet, a doctor, a count, and amuses herself with them and with the boy, who is in love with her at once and entirely. She teases him, makes him her page, orders him to leap from a high wall, kisses him, and he cannot understand why her eyes are sometimes full of tears. Then one night in the garden he discovers whom she really loves. One of the most celebrated stories in Russian literature, in a new English translation made for this edition.",
    "tags": ["Turgenev", "Ivan Turgenev", "First Love", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "love story", "public domain", "English audiobook"],
    "hashtags": "#Turgenev #audiobook #classicliterature #russianliterature #firstlove #publicdomain",
    "episodes": [
        {"title": "The Neighbours", "from_part": "I", "to_part": "VII", "thumb_art": "07_wool_winding",
         "blurb": "A notebook is read aloud. In the summer of 1833 a boy of sixteen spies a girl in a pink dress over the garden fence, is asked next door to hold a skein of wool, and spends an evening of forfeits that ends in a night of silent lightning.",
         "title_ru": "Соседи",
         "blurb_ru": "Из тетрадки читают вслух. Летом 1833 года шестнадцатилетний мальчик замечает через забор девушку в розовом платье, ему поручают держать клубок шерсти, а вечер фантов кончается ночью с немыми молниями."},
        {"title": "The Page", "from_part": "VIII", "to_part": "XV", "thumb_art": "32_rose_page",
         "blurb": "Love begins its torments. Zinaida plays with her admirers and with the boy, makes him leap from a wall, weeps, falls silent, and one day makes him her page.",
         "title_ru": "Паж",
         "blurb_ru": "Начинаются муки любви. Зинаида играет с поклонниками и с мальчиком, велит ему прыгнуть со стены, плачет, молчит и однажды делает его своим пажом."},
        {"title": "The Queen and the Fountain", "from_part": "XVI", "to_part": "XXII", "thumb_art": "34_queen_tale",
         "blurb": "A game of invention, a tale of a queen and a fountain in a dark garden, a night watch with a knife, and the discovery that ends the summer, and the years after.",
         "title_ru": "Королева и фонтан",
         "blurb_ru": "Игра в выдумки, рассказ о королеве и фонтане в тёмном саду, ночное бдение с ножом и открытие, которым кончается лето, и годы после."}],
    "ru": {
        "title": "Первая любовь",
        "author": "Иван Тургенев",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1860 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Сорокалетний мужчина читает друзьям тетрадку. Летом 1833 года ему было шестнадцать лет, он жил с родителями на даче под Москвой, когда в соседний флигель переехала бедная княгиня с двадцатиоднолетней дочерью Зинаидой. У Зинаиды целый двор поклонников: гусар, поэт, доктор, граф. Она забавляется ими и мальчиком, который влюбляется в неё сразу и всем сердцем. Она дразнит его, делает своим пажом, велит спрыгнуть с высокой стены, целует его, а он не понимает, отчего её глаза иногда полны слёз. А потом ночью в саду он узнаёт, кого она любит на самом деле. Одна из самых известных повестей русской литературы в новом английском переводе.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Тургенев #аудиокнига #русскаяклассика #перваялюбовь #общественноедостояние",
        "tags": ["Тургенев", "Иван Тургенев", "Первая любовь", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "о любви", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")

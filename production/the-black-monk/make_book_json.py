#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
EN = ["The Great Garden", "The Legend", "The Gardener's Request", "The Quarrel", "The Chosen One", "The Wedding", "The Armchair", "The Cure", "Sevastopol"]
RU = ["Большой сад", "Легенда", "Просьба садовода", "Ссора", "Избранник", "Свадьба", "Кресло", "Выздоровление", "Севастополь"]
ART = ["02_house_and_park", "11_black_column", "13_old_gardener", "15b_comforting", "17_monk_on_bench", "21_peaches", "25_winter_bedroom", "30_reaped_field", "36_sevastopol_bay"]
ALT = {
    "02_house_and_park": "A large house with columns and two stone lions, flower beds before it, and a park with pines falling to a river",
    "03_whimsical_garden": "Fruit trees clipped into globes, an umbrella, arches, a candelabrum and the year 1862, with gardeners at work",
    "04_smoke_orchard": "A blossoming orchard in straight rows at night, wrapped in the smoke of small fires",
    "09_legend_mirages": "A monk in black walks in the desert; his image rises from a lake again and again into the starry sky",
    "11_black_column": "A tall black whirlwind crosses a field of rye at sunset and a monk floats out of it towards a young man",
    "13_old_gardener": "A broad old gardener with grey whiskers grafting a branch among young trees",
    "15b_comforting": "A girl weeps on a sofa while a young man leans to comfort her",
    "17_monk_on_bench": "A young man and the black monk sit on a bench under a pine at dusk",
    "19_monk_close": "The face of the black monk: grey hair, black brows, a kind and sly smile",
    "21_peaches": "Peaches ripening in a glass orangery and being packed into crates",
    "24_wedding": "A noisy wedding feast with toasts and hired musicians",
    "25_winter_bedroom": "A winter night: the black monk sits in an armchair beside the bed by candlelight",
    "27_empty_armchair": "A man talks and gestures to an empty armchair while his wife looks on from the bed in alarm",
    "30_reaped_field": "A man with cropped hair stands alone in a reaped field under a red evening sky",
    "32_moonlit_hall": "Green moonlight lies on the floor and the piano of a great dark hall",
    "35_torn_pages": "A man throws torn pages out of a window, and the scraps fly into the blossoming garden",
    "36_sevastopol_bay": "A man on a hotel balcony above a moonlit bay with the lights of a town",
    "38_column_over_bay": "The black column and the monk come across the moonlit bay to the balcony",
    "39_garden_in_memory": "The garden in morning light, full of dewy flowers, and a girl in white on the path"}
FIG = [("I", 4, "03_whimsical_garden", "Espaliers, an umbrella of apple, and the year 1862 in plum trees.", "Шпалеры, зонт из яблони и 1862 из слив."),
       ("I", 6, "04_smoke_orchard", "Smoke in the orchard saves the blossom from the frost.", "Дым в саду спасает цвет от мороза."),
       ("II", 4, "09_legend_mirages", "The legend of the black monk.", "Легенда о черном монахе."),
       ("V", 20, "19_monk_close", "“Only the ordinary people, the people of the herd, are healthy and normal.”", "«Здоровы и нормальны только заурядные, стадные люди»."),
       ("VI", 12, "24_wedding", "The wedding is celebrated “with a flourish”.", "Свадьбу отпраздновали «с треском»."),
       ("VII", 13, "27_empty_armchair", "“Andryusha, whom are you talking to?”", "«Андрюша, с кем ты говоришь?»"),
       ("VIII", 14, "32_moonlit_hall", "Moonlight in the dark hall.", "Лунный свет в темном зале."),
       ("IX", 5, "35_torn_pages", "He had once torn up his dissertation and thrown it out of the window.", "Однажды он рвал свою диссертацию и бросал в окно."),
       ("IX", 13, "38_column_over_bay", "Across the bay.", "Через бухту."),
       ("IX", 20, "39_garden_in_memory", "The great garden with its flowers sprinkled with dew.", "Большой сад с роскошными цветами, обрызганными росой.")]
SNOW = ["28_winter_carriage"]
FLICKER = ["12_pamphlets", "14_reading_night", "14b_wine_at_dawn", "25_winter_bedroom", "37_table_and_letter"]
FOCUS = {"01_road_to_borisovka": [[.5, .7], [.8, .75], [.2, .45]], "02_house_and_park": [[.28, .5], [.8, .75], [.3, .8]],
         "03_whimsical_garden": [[.73, .5], [.3, .55], [.5, .75]], "04b_two_in_smoke": [[.5, .5], [.4, .45], [.15, .75]],
         "06_horse_apple_tree": [[.35, .65], [.75, .55], [.55, .4]], "08_music_evening": [[.65, .55], [.23, .7], [.82, .5]],
         "09_legend_mirages": [[.18, .7], [.65, .45], [.62, .72]], "11_black_column": [[.2, .65], [.5, .5], [.5, .2]],
         "17_monk_on_bench": [[.56, .65], [.4, .6], [.7, .4]], "19_monk_close": [[.5, .42], [.46, .42], [.54, .58]],
         "21_peaches": [[.3, .35], [.55, .7], [.78, .65]], "23_monk_at_dinner": [[.8, .55], [.5, .6], [.2, .6]],
         "25_winter_bedroom": [[.6, .55], [.25, .65], [.82, .3]], "26_ring_of_polycrates": [[.35, .72], [.7, .45], [.3, .45]],
         "36_sevastopol_bay": [[.2, .65], [.68, .35], [.45, .55]], "38_column_over_bay": [[.58, .45], [.25, .75], [.62, .72]],
         "39_garden_in_memory": [[.5, .6], [.2, .8], [.8, .75]]}
scenes = json.load(open("scenes.json"))

B = {
    "slug": "the-black-monk",
    "prefix": "The_Black_Monk",
    "lang": "en",
    "title": "The Black Monk",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1894,
    "title_original": "Чёрный монах",
    "publication_note": "written at Melikhovo in 1893, first published in the journal «Артист», 1894, No. 1",
    "source_note": "Russian text from ru.wikisource.org (the academic Complete Works, vol. 8), checked against ilibrary.ru. The nine chapters are Chekhov's; the chapter titles belong to this edition.",
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "figures": [{"part": p, "after": n, "art": a, "caption": c, "caption_ru": r} for p, n, a, c, r in FIG],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": {**{a: "snow" for a in SNOW}, **{a: "flicker" for a in FLICKER}},
    "episodes": [
        {"title": "The Legend", "title_ru": "Легенда", "from_part": "I", "to_part": "V", "thumb_art": "11_black_column",
         "blurb": "Kovrin, a young scholar with tired nerves, spends the summer with an old gardener and his daughter Tanya. A legend comes into his head about a black monk who will return to earth after a thousand years. Then, one evening in a field of rye, he sees him.",
         "blurb_ru": "Магистр Коврин, расстроивший себе нервы, приезжает на лето к старому садоводу и его дочери Тане. Ему вспоминается легенда о черном монахе, который через тысячу лет вернется на землю. И однажды вечером, в ржаном поле, он его видит."},
        {"title": "The Cure", "title_ru": "Выздоровление", "from_part": "VI", "to_part": "IX", "thumb_art": "36_sevastopol_bay",
         "blurb": "The wedding, the town, the winter night when Tanya sees her husband talking to an empty armchair. Kovrin is cured, and finds that something has gone that he cannot live without.",
         "blurb_ru": "Свадьба, город, зимняя ночь, когда Таня видит, что муж разговаривает с пустым креслом. Коврина вылечивают, и вместе с болезнью уходит то, без чего он не может жить."}],
    "glossary": [
        ["Master of Arts", "in Russia a high research degree, the step before a doctorate."],
        ["verst, sazhen", "a verst is 1.07 km; a sazhen is 2.13 m."],
        ["desiatina", "about 1.09 hectares."],
        ["Aport, Rennet, Borovinka, Antonovka", "varieties of apple."],
        ["Onegin, why should I deny it", "adapted from Tchaikovsky's opera Eugene Onegin."],
        ["Braga's serenade", "“The Angel's Serenade” by Gaetano Braga, a drawing-room favourite."],
        ["Kochubey", "“Rich and renowned is Kochubey” opens Pushkin's poem Poltava."],
        ["Gaucher", "Nicolas Gaucher, a French-born writer on fruit growing."],
        ["audiatur altera pars", "Latin: let the other side be heard."],
        ["sapienti sat", "Latin: enough for the wise."],
        ["mens sana in corpore sano", "Latin: a healthy mind in a healthy body."],
        ["many mansions", "John 14:2. “Rejoice evermore” is 1 Thessalonians 5:16."],
        ["Polycrates", "tyrant of Samos who threw away his ring to appease the gods; a fish brought it back."],
        ["Dormition Fast", "an Orthodox fast in the first half of August."],
        ["Elijah's Day", "20 July by the old calendar."],
        ["bromide", "potassium bromide, then the usual sedative."]],
    "thumb_art": "11_black_column",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "thumb_position": "20% 50%",
    "cover_bg": ["#12163a", "#3c3c26"],
    "summary": "A young scholar comes to rest at a famous orchard, and a black monk out of an old legend tells him he is one of God's chosen. Chekhov's strange and beautiful story of genius, madness and what it costs to be cured.",
    "site_description": "Andrei Kovrin, a young philosopher with worn-out nerves, goes to stay with the horticulturist who brought him up. There are smoke fires against the May frost, the old man's beloved garden, and his daughter Tanya. And there is a legend Kovrin cannot get out of his head: a black monk, a mirage a thousand years old, who is due to return. When the monk does come, he brings Kovrin joy, and the certainty that he is a genius. Then those who love him set about curing him. Chekhov's story of 1894 in a new English translation with original illustrations.",
    "tags": ["Chekhov", "Anton Chekhov", "The Black Monk", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "public domain", "English audiobook", "short story"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Чёрный монах",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Повесть, напечатанная в 1894 году. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст с ru.wikisource.org (по Полному собранию сочинений, том 8), сверен с ilibrary.ru. Девять глав принадлежат Чехову; названия глав даны в этом издании.",
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Магистр Андрей Коврин утомился, расстроил себе нервы и уезжает на лето в деревню, к садоводу, который его вырастил. Там дымные костры спасают сад от майского мороза, там растет Таня, дочь садовода. И там Коврину не дает покоя легенда о черном монахе, мираже, который через тысячу лет должен вернуться на землю. Монах приходит и приносит с собой радость и уверенность, что Коврин гений. А потом близкие начинают его лечить. Повесть Чехова о гении, безумии и цене выздоровления.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Чехов #аудиокнига #русскаяклассика #чёрныймонах #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Чёрный монах", "Коврин", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used >= set(ART) | {f[2] for f in FIG}, (set(ART) | {f[2] for f in FIG}) - used
assert set(ALT) >= set(ART) | {f[2] for f in FIG} and all(len(v) == 3 for v in FOCUS.values()) and set(FOCUS) <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes")

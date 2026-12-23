#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

P = "The_Bishop"
K = ["I", "II", "III", "IV"]
EN = ["Palm Sunday Eve", "Palm Sunday", "The Weight of Office", "Holy Week"]
RU = ["Под вербное", "Вербное воскресенье", "Бремя сана", "Страстная неделя"]
ALT = {
    "01_vigil": "The all-night vigil: a packed, misty church lit by hundreds of candles, the bishop in gold vestments weeping, an old woman with a willow branch smiling at him from the crowd",
    "02_carriage": "A moonlit sandy road: the bishop's carriage with two black horses, white birches, graves with white crosses and pilgrims trudging beside the road",
    "03_monastery": "The Pankratiev Monastery by moonlight: a white battlemented wall, a tall bell tower, golden domes, a lit gateway and black-robed monks",
    "04_lesopolye": "A summer morning in the village of Lesopolye: a white church with a green dome, huts, a gypsy wagon, sheep and a barefoot boy in a white shirt",
    "05_obnino": "A procession with the wonder-working icon through a sunny village, a bell tower, birches, and the barefoot boy Pavlusha walking in front",
    "06_sisoy": "A moonlit bedroom: the bishop sitting up on his bed in a white shirt, old Father Sisoy with a candle, bulging eyes and a greenish beard",
    "07_dinner": "Dinner in a sunny room: the bishop at the table with his old mother in a kerchief and his small niece Katya, her red hair standing like a halo",
    "08_voices": "The bishop lying ill in a dark moonlit bedroom while through an open door Father Sisoy, his mother and Katya sit talking by a samovar",
    "09_abroad": "A memory of the south: a white church by a warm blue sea, cypresses, a blind beggar woman with a guitar and the bishop at a high window",
    "10_petitions": "The bishop at his desk among towers of paper while frightened petitioners bow to the ground and a flung petition lies on the floor",
    "11_yerakin": "The young merchant Yerakin shouting and waving his arms before the weary bishop in a lamplit room",
    "12_vespers": "Vespers in a dark church: monks singing with candles at the choir, and the bishop sitting alone in the shadowed sanctuary, weeping",
    "13_spring": "Thursday in Holy Week: the cathedral, trees in blossom, water in the ditches, larks in a blue sky and people going home in the sun",
    "14_katya": "The darkened bedroom with sunlight in stripes through the shutters, the bishop ill in bed and little Katya in tears at his side, the bishop's old mother praying at the door",
    "15_gospels": "The service of the Twelve Gospels: the bishop in gold reading at a lectern before a sea of candle flames",
    "16_vinegar": "Night: old Sisoy, candle burning, bending over the sick bishop with a cup of vodka and vinegar",
    "17_doctor": "Morning: the grey-bearded monastery doctor shaking his head at the bishop's bed, the frightened cell-attendant at the door",
    "18_mother": "The old mother kneeling at the bed, kissing her son's face and hands, pale Katya standing beside her",
    "19_field": "A bright field under a huge sunny sky: a simple man in a grey coat walking free along a path with a little stick",
    "20_easter": "Easter day in the town: bell tower and gold domes, swings, bunting, a crowd on the market square",
    "21_cow": "Evening in a remote little town: the old woman at the pasture fence with her cow and two neighbours, a red sunset behind the huts",
}
FOCUS = {"01_vigil": [[0.27, 0.55], [0.72, 0.5], [0.5, 0.82]], "02_carriage": [[0.3, 0.8], [0.7, 0.72], [0.78, 0.2]],
         "03_monastery": [[0.47, 0.32], [0.78, 0.45], [0.22, 0.68]], "04_lesopolye": [[0.44, 0.7], [0.68, 0.38], [0.86, 0.82]],
         "05_obnino": [[0.47, 0.7], [0.33, 0.78], [0.1, 0.4]], "06_sisoy": [[0.37, 0.65], [0.62, 0.68], [0.77, 0.28]],
         "07_dinner": [[0.3, 0.5], [0.5, 0.5], [0.76, 0.5]], "08_voices": [[0.13, 0.86], [0.74, 0.55], [0.15, 0.3]],
         "09_abroad": [[0.18, 0.82], [0.66, 0.5], [0.76, 0.9]], "10_petitions": [[0.5, 0.62], [0.15, 0.75], [0.12, 0.62]],
         "11_yerakin": [[0.66, 0.55], [0.3, 0.65], [0.56, 0.3]], "12_vespers": [[0.55, 0.72], [0.12, 0.72], [0.5, 0.5]],
         "13_spring": [[0.15, 0.45], [0.6, 0.45], [0.72, 0.88]], "14_katya": [[0.62, 0.65], [0.28, 0.88], [0.8, 0.3]],
         "15_gospels": [[0.5, 0.65], [0.2, 0.72], [0.7, 0.2]], "16_vinegar": [[0.68, 0.75], [0.2, 0.75], [0.86, 0.78]],
         "17_doctor": [[0.63, 0.65], [0.15, 0.78], [0.88, 0.7]], "18_mother": [[0.25, 0.75], [0.64, 0.65], [0.2, 0.82]],
         "19_field": [[0.5, 0.8], [0.72, 0.15], [0.3, 0.9]], "20_easter": [[0.78, 0.35], [0.2, 0.55], [0.8, 0.85]],
         "21_cow": [[0.33, 0.65], [0.75, 0.8], [0.19, 0.65]]}
FX = {"01_vigil": "flicker", "06_sisoy": "flicker", "08_voices": "flicker", "12_vespers": "flicker", "14_katya": "flicker", "15_gospels": "flicker",
      "16_vinegar": "flicker", "18_mother": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org (the copy of ilibrary.ru, after the Complete Works in 30 volumes, vol. 10), compared with the copy at "
          "ilibrary.ru. Two obvious scanning errors were corrected. The four numbered parts are the author's own; their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки (копия ilibrary.ru, по Полному собранию сочинений в 30 томах, т. 10), сверен с копией на ilibrary.ru. "
          "Исправлены две очевидные опечатки. Четыре пронумерованные части — авторские; их названия сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "the-bishop",
    "prefix": P,
    "lang": "en",
    "title": "The Bishop",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1902,
    "title_original": "Архиерей",
    "publication_note": "first published in the magazine «Журнал для всех», 1902, no. 4",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_vigil", "II": "07_dinner", "III": "10_petitions", "IV": "13_spring"},
    "figures": [
        {"part": "I", "after": 3, "art": "02_carriage", "caption": "The road to the monastery", "caption_ru": "Дорога к монастырю"},
        {"part": "I", "after": 15, "art": "04_lesopolye", "caption": "Lesopolye", "caption_ru": "Лесополье"},
        {"part": "II", "after": 19, "art": "09_abroad", "caption": "The blind woman with the guitar", "caption_ru": "Слепая нищая с гитарой"},
        {"part": "III", "after": 5, "art": "12_vespers", "caption": "In the dark sanctuary", "caption_ru": "В темном алтаре"},
        {"part": "IV", "after": 5, "art": "14_katya", "caption": "“Uncle dear”", "caption_ru": "«Дядечка»"},
        {"part": "IV", "after": 30, "art": "15_gospels", "caption": "The Twelve Gospels", "caption_ru": "Двенадцать евангелий"},
        {"part": "IV", "after": 47, "art": "18_mother", "caption": "“Pavlusha, answer me!”", "caption_ru": "«Павлуша, отвечай же мне!»"},
        {"part": "IV", "after": 51, "art": "20_easter", "caption": "Easter in the town", "caption_ru": "Пасха в городе"},
    ],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["bishop, suffragan bishop", "Peter is a suffragan (assistant) bishop: he serves under the diocesan bishop, the old and sick head of the diocese."],
        ["Your Grace", "the proper form of address to a bishop (in Russian, “vashe preosvyashchenstvo”); “most reverend” is Sisoy's fussy variant."],
        ["cell-attendant", "a monk or lay brother who serves a bishop in his private rooms (his “cell”)."],
        ["hieromonk, archimandrite, archpriest", "a monk who is also a priest; the highest rank of a monastery priest; a senior priest of a town."],
        ["rural dean", "a priest in charge of a group of parishes, who reports on the conduct of the clergy."],
        ["Palm Sunday, willow branches", "in Russia willow twigs with silvery buds stand for palms; they are blessed at the vigil on the eve of the feast."],
        ["all-night vigil, matins, vespers", "the long evening and night services of the Orthodox Church; matins is the early-morning service."],
        ["canon, choir loft", "the canon is a long sung text read during the service; the loft is the gallery where the choir stands."],
        ["holy fool", "a person thought to be touched by God, who cries out or speaks in riddles in church."],
        ["skullcap", "the soft black cap of a monk (skufia)."],
        ["proskomedia, communion loaves", "the preparation of the bread and wine before the liturgy; the priest lifts a piece from each small loaf for the names on the notes “for health” (the living) and “for the repose” (the dead)."],
        ["Washing of the Feet, Twelve Gospels", "services of Holy Thursday: the bishop washes the feet of twelve clergy, and in the evening twelve readings from the Passion are read by candlelight. The first begins “Now is the Son of Man glorified.”"],
        ["the Bridegroom, the adorned chamber", "the hymn of Holy Week services: “Behold, the Bridegroom comes at midnight… I see thy bridal chamber adorned.”"],
        ["Dormition", "the feast of the Falling Asleep of the Virgin, 15 August."],
        ["Jehudiel's ass, betula kinderbalsamica secuta", "the first is an invented Bible reference, the second a schoolmaster's mock Latin, roughly “the birch, balm for children, applied”."],
        ["green serpent, Serpent-Seer", "to drink “to the green serpent” is to drink oneself into delirium; his nickname means one who sees serpents."],
        ["kopeck, verst", "a hundredth of a rouble; a verst is about 1.07 kilometres."],
        ["typhoid fever", "then a common and often fatal disease; the bleeding from the bowels is one of its dangers."]],
    "thumb_art": "01_vigil",
    "thumb_position": "50% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#0c1230", "#1c2a58"],
    "summary": "On the eve of Palm Sunday a bishop, weary and ill, weeps in church for no reason he can name; his old mother has come to see him after nine years, but in his high rank she cannot find her son. In his last week of life he longs to be an ordinary man.",
    "site_description": "The vigil on the eve of Palm Sunday. Bishop Peter, tired and feverish, weeps in the crowded church, and the whole congregation weeps with him. That night he learns that his old mother has arrived after nine years with his little niece Katya. But the mother, who once took her children to visit relations, now speaks to him shyly, as to a great person, and the whole province bows low before him and tells him nothing. As Holy Week passes, his fever rises; old Father Sisoy rubs him with candle tallow and grumbles; in his last hours he recalls his village childhood, a southern sea and a blind woman's song, and feels himself at last a simple, free man walking in a field. Chekhov's late story (1902), one of his most delicate, ends with the Easter bells ringing over the town; a month later no one remembers him.",
    "tags": ["Chekhov", "Anton Chekhov", "The Bishop", "Arkhierei", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Архиерей",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1902 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Всенощная под вербное воскресенье. Преосвященный Пётр, усталый, больной, плачет в переполненной церкви, и вместе с ним плачет весь народ. Ночью он узнаёт, что приехала мать, которую он не видел девять лет, с маленькой племянницей Катей. Но мать, когда-то возившая его к родным, говорит с ним робко, как с важным лицом, а вся епархия кланяется ему в ноги и не говорит ни слова по-человечески. Идёт Страстная неделя, жар усиливается; старик Сисой растирает архиерея свечным салом и ворчит; перед смертью ему вспоминаются деревенское детство, южное море и песня слепой нищей, и ему кажется, что он простой человек и свободно идёт по полю. Поздний рассказ Чехова (1902) кончается Пасхой: над городом звонят колокола, а через месяц о преосвященном уже никто не вспоминает.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Чехов #аудиокнига #русскаяклассика #архиерей #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Архиерей", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) == set(FOCUS) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(PICTURES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")

#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V", "VI"]
EN = ["The Feast", "The Question", "The Desert", "The Sculptor", "Rome", "Augustus"]
RU = ["Пир", "Вопрос", "Пустыня", "Скульптор", "Рим", "Август"]
ART = ["01_feast", "03_question", "07_red_disc", "09_sculptor_moon", "16_ship", "23_augustus"]
ALT = {
    "01_feast": "A festive table in the house of Mary and Martha: Lazarus in a golden and purple wedding robe among rejoicing friends",
    "02_wedding_garment": "Lazarus, heavy and silent, his face grey-blue, in bright wedding clothes between two lamps",
    "03_question": "The table has fallen silent around Lazarus; the musical instruments lie put aside",
    "30_withered_tree": "A grey man beside a withered tree under a blue sky, while a fountain plays",
    "31_tedium": "Grey figures standing far apart in a dim haze, each with a small light of his own",
    "04_night_vision": "Under a night sky the huge image of the bridegroom rises before the departing guests",
    "05_open_door": "A deserted house at night, its door swinging open, cypresses bending in the wind and sand drifting in",
    "06_noon_stone": "Lazarus in a faded robe sitting motionless on a stone under the noon sun",
    "07_red_disc": "The black figure of a tall, stout man against an enormous red setting sun",
    "08_hollow_world": "Temples, houses and a man grown transparent in the darkness, with funeral candles burning above",
    "09_sculptor_moon": "A man in a white tunic walking a moonlit road among black cypresses",
    "10_sunset_meeting": "At sunset a rich Roman with an armed slave addresses Lazarus, who sits on his stone",
    "11_night_shadow": "Night in the desert: two seated men and a gigantic shadow behind them",
    "12_storm": "A ship with a red sail in a violent storm, a man in white standing on deck",
    "13_butterfly": "A shapeless heap of carved marble with one delicate white butterfly, and two men looking at it",
    "14_garden": "A sunny garden with a satyr fountain and butterflies; the sculptor sits motionless on a marble bench",
    "15_cortege": "Trumpeters lead a canopied cart carrying Lazarus through an empty village",
    "16_ship": "A richly adorned ship with a red sail on the blue sea, Lazarus sitting alone at the stern",
    "17_rome": "Lazarus among the gaily dressed crowd and temples of Rome",
    "18_revel": "A reveller raising a cup amid falling rose petals, while Lazarus stands by in silence",
    "19_lovers": "A young man and woman embracing at dusk among graveyard cypresses",
    "20_sage": "An old sage lifting his hand as written leaves scatter into darkness",
    "21_painters": "By lamplight a painter and a barber work on the face of Lazarus, now an old man with a white beard",
    "22_palace": "Lazarus walking up the red carpet of a marble palace between rows of courtiers",
    "23_augustus": "The emperor Augustus before his golden throne, face to face with Lazarus",
    "32_eagle": "Augustus lifting his arm on a terrace above Rome at sunrise, eagles overhead",
    "24_gaze": "Two great calm eyes looking out of a deepening blue darkness",
    "25_falling_cities": "A golden throne, temples and cities tumbling into a black void",
    "26_lights": "The emperor looking out over the many small lights of the city at night",
    "27_return": "Lazarus, blind, sitting again on his stone in the desert wind, a dark band of shadow over his eyes",
    "28_cross": "Against a red sunset a dark figure with outstretched arms, like a cross",
    "29_empty_stone": "The empty stone in the evening desert, footprints leading away to the west",
}
FOCUS = {"01_feast": [[0.5, 0.45], [0.2, 0.65], [0.82, 0.6]], "03_question": [[0.5, 0.4], [0.25, 0.65], [0.8, 0.65]],
         "05_open_door": [[0.5, 0.65], [0.14, 0.45], [0.85, 0.4]], "10_sunset_meeting": [[0.33, 0.55], [0.7, 0.65], [0.17, 0.6]],
         "13_butterfly": [[0.57, 0.55], [0.5, 0.35], [0.8, 0.65]], "14_garden": [[0.7, 0.6], [0.18, 0.5], [0.5, 0.3]],
         "16_ship": [[0.5, 0.45], [0.76, 0.45], [0.3, 0.6]], "18_revel": [[0.3, 0.6], [0.7, 0.55], [0.5, 0.75]],
         "21_painters": [[0.5, 0.35], [0.3, 0.6], [0.7, 0.55]], "23_augustus": [[0.27, 0.55], [0.7, 0.6], [0.5, 0.4]],
         "29_empty_stone": [[0.5, 0.8], [0.2, 0.65], [0.8, 0.5]]}
FX = {a: "flicker" for a in ("02_wedding_garment", "18_revel", "21_painters", "20_sage")}
FX["12_storm"] = "rain"

SRC_EN = ("Russian text from ru.wikisource.org (taken from az.lib.ru: L. N. Andreyev, Collected Works in Six Volumes, vol. 2, Moscow, 1990); "
          "two evident misprints and two lost paragraph breaks are corrected. The story was first published in the journal «Золотое руно», 1906. "
          "The six parts are the author's; their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки (по az.lib.ru: Л. Н. Андреев, Собрание сочинений в шести томах, т. 2, М., 1990); исправлены две явные опечатки "
          "и два пропущенных абзацных отступа. Впервые напечатано в журнале «Золотое руно», 1906. Деление на шесть частей авторское; "
          "названия частей даны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "lazarus",
    "prefix": "Lazarus",
    "lang": "en",
    "title": "Lazarus",
    "author": "Leonid Andreyev",
    "author_ru": "Леонид Андреев",
    "year": 1906,
    "title_original": "Елеазар",
    "publication_note": "first published in the journal «Золотое руно», 1906, No. 11–12",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["Lazarus", "in the Gospel of John, the man of Bethany whom Jesus raised from the dead after he had lain in the tomb; in Russian, Eleazar."],
        ["Mary and Martha", "the sisters of Lazarus."],
        ["the Teacher", "Jesus; the story never names him."],
        ["timbrel, cithara, psaltery", "ancient instruments: a hand drum and two kinds of stringed instrument."],
        ["Augustus", "the first Roman emperor, who ruled from 27 BC to AD 14; the story freely sets him after the raising of Lazarus."],
        ["Caesar", "a title of the emperor; the “great Caesar” whom Aurelius quotes is Julius Caesar."],
        ["Falernian", "a famous wine of ancient Italy."],
        ["Medusa", "in Greek myth, a monster whose look turned people to stone."],
        ["Midland Sea", "the Mediterranean."],
        ["naiad, centaur", "a water nymph; a creature half man, half horse."],
        ["fine linen", "the costly cloth called byssus, dyed purple for the rich."],
        ["Eternal City", "Rome."]],
    "thumb_art": "02_wedding_garment",
    "thumb_position": "50% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#170a20", "#251015"],
    "summary": "Lazarus has been three days in the grave and has come back. His friends feast around him, until someone asks what he saw there. From that hour no one who meets his eyes can live as before: not a sculptor from Rome, not the lovers, not the sage, not the emperor Augustus himself.",
    "site_description": "What did Lazarus see in the three days he lay in the grave? Leonid Andreyev's story of 1906 begins where the Gospel miracle ends. The risen man sits in his bright wedding clothes at a joyful table, and then he looks up. A Roman sculptor travels to Judaea to win him back to the beauty of life; at last Augustus summons him to Rome and meets his gaze face to face. One of the darkest and most powerful works of the Russian Silver Age. A story for adult readers: it dwells on death and despair and contains a scene of cruel punishment.",
    "tags": ["Andreyev", "Leonid Andreyev", "Lazarus", "Eleazar", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "Silver Age", "public domain", "English audiobook"],
    "hashtags": "#LeonidAndreyev #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Елеазар",
        "author": "Леонид Андреев",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1906 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Что увидел Елеазар за три дня в могиле? Рассказ Леонида Андреева 1906 года начинается там, где кончается евангельское чудо. Воскресший сидит в ярких брачных одеждах за радостным столом — и поднимает глаза. Римский скульптор едет в Иудею, чтобы вернуть его к красоте жизни; наконец сам Август призывает его в Рим и встречает его взгляд. Одна из самых мрачных и сильных вещей Серебряного века. Для взрослых читателей: рассказ о смерти и отчаянии, в нём есть сцена жестокой расправы.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#ЛеонидАндреев #аудиокнига #русскаяклассика #елеазар #общественноедостояние",
        "tags": ["Андреев", "Леонид Андреев", "Елеазар", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "Серебряный век", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) and set(ART) <= used and set(FX) <= used and set(FOCUS) <= used, (used ^ set(PICTURES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")

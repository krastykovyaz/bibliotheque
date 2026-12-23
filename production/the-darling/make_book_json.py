#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json, sys
sys.dont_write_bytecode = True
from make_art import PICTURES

K = ["I", "II", "III", "IV"]
EN = ["Vanichka", "Vasichka", "Volodichka", "Sashenka"]
RU = ["Ваничка", "Васичка", "Володичка", "Сашенька"]
# picture: (alt text, three points the camera looks at, caption EN, caption RU)
PIC = {
    "01_porch": ("Olenka sitting on the little porch of her house, a black cat nearby, rain clouds coming up", [[0.67, 0.65], [0.15, 0.66], [0.78, 0.15]], "", ""),
    "02_kukin_sky": ("Kukin throwing up his hands in the rain in the middle of the yard, Olenka on the porch", [[0.43, 0.55], [0.79, 0.65], [0.17, 0.45]], "“Again!”", "— Опять!"),
    "03_listening": ("Olenka listening with a tear to the thin, despairing Kukin by a rainy window", [[0.27, 0.55], [0.77, 0.55], [0.5, 0.32]], "She listened in silence", "Оленька слушала молча"),
    "04_window": ("Olenka at her lit window at night, Kukin below, rockets bursting over the Tivoli garden", [[0.67, 0.55], [0.33, 0.75], [0.15, 0.24]], "At the window", "У окошка"),
    "05_cash_window": ("Olenka smiling in the box office of the pleasure garden among coloured lanterns", [[0.46, 0.55], [0.17, 0.72], [0.76, 0.72]], "In the box office", "В кассе"),
    "06_hens": ("Olenka awake at her window under the stars, and the hens awake in the henhouse", [[0.19, 0.5], [0.78, 0.6], [0.4, 0.18]], "Like the hens", "Как куры"),
    "07_telegram": ("Olenka in a shawl holding the telegram, the messenger at the gate in the rain", [[0.23, 0.4], [0.31, 0.52], [0.8, 0.68]], "The telegram", "Телеграмма"),
    "08_walk_from_church": ("Olenka in deep mourning walking home from church beside Pustovalov in a straw hat", [[0.45, 0.55], [0.62, 0.45], [0.23, 0.4]], "On the way from church", "От обедни"),
    "09_timber_office": ("Olenka in the timber office holding her cheeks in horror before a customer, logs outside the window", [[0.6, 0.55], [0.27, 0.35], [0.8, 0.65]], "“The freight rates!”", "— Какой тариф!"),
    "10_timber_dream": ("A regiment of angry logs marching by moonlight on the timber yard", [[0.55, 0.65], [0.16, 0.6], [0.86, 0.17]], "The dream of timber", "Лесной сон"),
    "11_tea_table": ("Pustovalov and Olenka at tea with a samovar, jams, pie and ring-rolls", [[0.25, 0.6], [0.5, 0.65], [0.76, 0.6]], "“We get on well”", "— Ничего, живем хорошо"),
    "12_cards": ("Olenka playing cards by candlelight with the young veterinary surgeon in his uniform", [[0.25, 0.6], [0.76, 0.6], [0.5, 0.68]], "An evening at cards", "Вечер за картами"),
    "13_newspaper": ("The veterinary surgeon reading the newspaper to Olenka over tea in the little garden", [[0.38, 0.6], [0.7, 0.55], [0.85, 0.3]], "In the little garden", "В садике"),
    "14_empty_yard": ("A thin Olenka in grey alone on her porch in an empty yard at dusk", [[0.71, 0.65], [0.15, 0.3], [0.9, 0.82]], "The empty yard", "Пустой двор"),
    "15_cat_window": ("The old house in the snow, Olenka and the black cat at the window", [[0.26, 0.64], [0.5, 0.35], [0.78, 0.6]], "In winter she sits at the window", "Зимой сидит она у окна"),
    "16_gate_return": ("The veterinary surgeon, grey and in civilian clothes, at the gate while the town herd goes by in clouds of dust", [[0.54, 0.5], [0.73, 0.52], [0.18, 0.62]], "At the gate", "За воротами"),
    "17_sasha_cat": ("The house being painted, Olenka with her arms akimbo, and Sasha running after the cat", [[0.76, 0.7], [0.54, 0.55], [0.37, 0.35]], "Sasha arrives", "Приехал Саша"),
    "18_lesson": ("Sasha reading his geography lesson by the lamp while Olenka looks at him tenderly", [[0.46, 0.55], [0.76, 0.55], [0.74, 0.27]], "“An island is a piece of land…”", "— Островом называется часть суши…"),
    "19_morning": ("Sasha asleep with the morning sun in the room, Olenka sorry to wake him", [[0.2, 0.65], [0.72, 0.55], [0.75, 0.28]], "It is time for school", "В гимназию пора"),
    "20_to_school": ("Sasha in his big cap walking to the gymnasium, Olenka following with a sweet in her hand", [[0.67, 0.72], [0.31, 0.55], [0.78, 0.38]], "Behind him comes Olenka", "За ним идет Оленька"),
    "21_night_knock": ("Olenka sitting up in bed in fear at a knock in the night", [[0.27, 0.45], [0.8, 0.4], [0.5, 0.7]], "A knock at the gate", "Стук в калитку"),
    "22_asleep": ("Olenka asleep with the black cat at her side, and Sasha asleep in the next room", [[0.15, 0.75], [0.7, 0.75], [0.5, 0.68]], "Asleep", "Всё спокойно"),
}
FX = {a: "flicker" for a in ("07_telegram", "12_cards", "22_asleep")}
# pictures of the reading edition (part openers in "art", the rest framed after a paragraph)
FIGS = [("I", 5, "02_kukin_sky"), ("I", 11, "04_window"), ("I", 15, "05_cash_window"), ("I", 23, "07_telegram"),
        ("II", 6, "10_timber_dream"), ("II", 11, "11_tea_table"), ("III", 11, "15_cat_window"),
        ("IV", 7, "17_sasha_cat"), ("IV", 12, "18_lesson"), ("IV", 24, "20_to_school")]
ART = {"I": "01_porch", "II": "08_walk_from_church", "III": "13_newspaper", "IV": "16_gate_return"}

SRC_EN = ("Russian text from ru.wikisource.org (after the Complete Works in 30 volumes, vol. 10), compared with the copy at ilibrary.ru. "
          "The author does not divide the story: the four parts and their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки (по Полному собранию сочинений в 30 томах, т. 10), сверен с копией на ilibrary.ru. "
          "У автора рассказ не делится на части: четыре части и их названия сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "the-darling",
    "prefix": "The_Darling",
    "lang": "en",
    "title": "The Darling",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1899,
    "title_original": "Душечка",
    "publication_note": "first published in «Семья» (The Family), 3 January 1899",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": ART,
    "figures": [{"part": p, "after": n, "art": a, "caption": PIC[a][2], "caption_ru": PIC[a][3]} for p, n, a in FIGS],
    "scenes": scenes,
    "art_alt": {a: v[0] for a, v in PIC.items()},
    "focus": {a: v[1] for a, v in PIC.items()},
    "fx": FX,
    "glossary": [
        ["Olenka", "a pet form of Olga; Vanichka, Vasichka, Volodichka and Sashenka are pet forms of Ivan, Vassily, Vladimir and Alexander."],
        ["collegiate assessor", "a civil servant of middle rank."],
        ["progymnasium", "a school with only the lower forms of a gymnasium."],
        ["Faust Inside Out, Orpheus", "comic operettas: Hervé’s parody of Faust and Offenbach’s Orpheus in the Underworld."],
        ["Little Russian", "the old official name for Ukrainian."],
        ["Holy Week, Easter week", "the week before Easter and the week after it; theatres were shut in much of Lent."],
        ["arshin, vershok", "old measures: about 71 cm and 4.4 cm."],
        ["weepers", "white bands on a mourning dress."],
        ["pearl disease", "tuberculosis of cattle."],
        ["gymnasium", "a secondary school with Latin; the “modern” schools taught science instead and led to fewer careers."]],
    "thumb_art": "04_window",
    "thumb_position": "100% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#151a44", "#241426"],
    "summary": "Olenka cannot live without loving someone, and whoever she loves, his opinions become hers: a theatre manager's, a timber merchant's, a veterinary surgeon's. Left alone, she has none at all, until a small schoolboy comes into her yard.",
    "site_description": "Everyone calls Olenka Plemyannikova “darling”. She is kind, rosy and always in love, and she thinks exactly what the man beside her thinks: with a theatre manager nothing in the world matters but the theatre, with a timber merchant nothing but timber, with a veterinary surgeon nothing but the health of cattle. When there is no one, she has no opinion about anything. Chekhov's story of 1899 is funny and sad at once, and readers have argued about Olenka ever since: Tolstoy loved her and thought that the author, meaning to laugh at her, had blessed her instead.",
    "tags": ["Chekhov", "Anton Chekhov", "The Darling", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Душечка",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1899 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Оленьку Племянникову все зовут душечкой. Она добрая, румяная, всегда кого-нибудь любит и думает в точности то же, что человек, который рядом: с антрепренером нет на свете ничего важнее театра, с управляющим лесным складом — леса, с ветеринаром — здоровья домашних животных. А когда рядом никого нет, у нее нет никаких мнений. Рассказ Чехова 1899 года и смешной, и грустный, и об Оленьке спорят до сих пор: Толстой очень любил этот рассказ и считал, что автор хотел посмеяться над героиней, а вместо этого благословил ее.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Чехов #аудиокнига #русскаяклассика #душечка #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Душечка", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(PIC) and set(ART.values()) <= used and set(FX) <= used and {a for _, _, a in FIGS} <= used, used ^ set(PICTURES)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")

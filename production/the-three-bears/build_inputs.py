#!/usr/bin/env python3
"""The Three Bears (L. N. Tolstoy, from the New Primer, 1875): our own English translation, parts, speakers, scenes, book.json."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-tale-of-the-fisherman-and-the-fish"))
import make_art_bears  # noqa: F401  (registers the pictures)
from kids_inputs import build

EN = [
"A little girl went off from home into the forest. In the forest she got lost and began to look for the way home, but she did not find it, and came instead to a little house in the forest.",
"The door was open: she looked in at the door, saw that there was nobody in the little house, and went in. Three bears lived in this little house. One bear was the father, and his name was Mikhail Ivanych. He was big and shaggy. The other was a she-bear. She was smaller, and her name was Nastasya Petrovna. The third was a little bear cub, and his name was Mishutka. The bears were not at home, they had gone out for a walk in the forest.",
"There were two rooms in the little house: one was the dining room, the other the bedroom. The girl went into the dining room and saw on the table three bowls of soup. The first bowl, a very big one, was Mikhail Ivanych's. The second bowl, a smaller one, was Nastasya Petrovna's; the third, a little blue bowl, was Mishutka's. Beside each bowl lay a spoon: a big one, a middle-sized one and a little one.",
"The girl took the very biggest spoon and supped from the very biggest bowl; then she took the middle-sized spoon and supped from the middle-sized bowl, then she took the little spoon and supped from the little blue bowl; and Mishutka's soup seemed to her the best of all.",
"The girl wanted to sit down, and she saw three chairs by the table: a big one, Mikhail Ivanych's, another, smaller one, Nastasya Petrovna's, and a third, a little one with a little blue cushion, Mishutka's. She climbed on to the big chair and fell off; then she sat on the middle-sized chair, and it was uncomfortable; then she sat on the little chair and laughed, it was so nice. She took the little blue bowl on to her knees and began to eat. She ate up all the soup and began to rock on the chair.",
"The little chair broke, and she fell on the floor. She got up, picked up the little chair and went into the other room. There stood three beds: one big one, Mikhail Ivanych's, another middle-sized one, Nastasya Petrovna's, and a third little one, Mishenka's. The girl lay down in the big one, and it was much too roomy for her; she lay down in the middle-sized one, and it was too high; she lay down in the little one, and the little bed was just exactly right for her, and she fell asleep.",
"And the bears came home hungry and wanted their dinner. The big bear took his bowl, looked into it and roared in a terrible voice: “Who has been supping from my bowl!”",
"Nastasya Petrovna looked into her bowl and growled, not so loudly: “Who has been supping from my bowl!”",
"And Mishutka saw his empty little bowl and squeaked in a thin voice: “Who has been supping from my bowl and supped it all up!”",
"Mikhail Ivanych looked at his chair and growled in a terrible voice: “Who has been sitting on my chair and moved it from its place!”",
"Nastasya Petrovna looked at her chair and growled, not so loudly: “Who has been sitting on my chair and moved it from its place!”",
"Mishutka looked at his broken little chair and squeaked: “Who has been sitting on my chair and broken it!”",
"The bears came into the other room. “Who has been lying in my bed and rumpled it!” roared Mikhail Ivanych in a terrible voice. “Who has been lying in my bed and rumpled it!” growled Nastasya Petrovna, not so loudly. And Mishenka set a little stool in place, climbed up into his little bed and squeaked in a thin voice: “Who has been lying in my bed!” And all at once he saw the girl and squealed as though he were being cut: “There she is! Hold her, hold her! There she is! There she is! Ai-ai-ai! Hold her!”",
"He wanted to bite her. The girl opened her eyes, saw the bears and rushed to the window. The window was open, she jumped out of the window and ran away. And the bears did not catch her.",
]

PARTS = [
    ("I", "The Little House in the Forest", "Домик в лесу", "1_forest", [1, 2, 3]),
    ("II", "Spoons, Chairs and Beds", "Ложки, стулья и кровати", "5_chairs", [4, 5, 6]),
    ("III", "The Bears Come Home", "Медведи вернулись", "9_home", [7, 8, 9, 10, 11, 12, 13, 14]),
]
SCENES = [(1, 1, "1_forest"), (2, 1, "2_door"), (2, ("В домике этом жили", "Three bears lived"), "3_walk"), (3, 1, "4_bowls"), (4, 1, "4b_tasting"),
          (5, 1, "5_chairs"), (6, 1, "6_broken"), (6, ("Там стояли три кровати", "There stood three beds"), "7_beds"),
          (6, ("Девочка легла в большую", "The girl lay down in the big one"), "8_asleep"), (7, 1, "9_home"), (8, 1, "10_mother"),
          (9, 1, "11_empty"), (10, 1, "12_chairs"), (12, 1, "12b_cubchair"), (13, 1, "13_bedroom"), (14, 1, "14_escape")]
FIGURES = [
    (2, None, "3_walk", "Three bears are out for a walk.", "Три медведя гуляют по лесу."),
    (3, None, "4_bowls", "Three bowls and three spoons.", "Три чашки и три ложки."),
    (4, None, "4b_tasting", "Mishutka's soup is the best of all.", "Мишуткина похлебка лучше всех."),
    (6, None, "8_asleep", "The little bed is just right.", "Кроватка пришлась как раз впору."),
    (9, None, "11_empty", "“...and supped it all up!”", "«…и все выхлебал!»"),
    (12, None, "12b_cubchair", "The little chair is broken.", "Стульчик сломан."),
    (14, None, "14_escape", "Out of the window and away!", "Выскочила в окно и убежала!"),
]
M, N, K = "MIKHAIL", "NASTASYA", "MISHUTKA"
SPEECH = {7: [M], 8: [N], 9: [K], 10: [M], 11: [N], 12: [K], 13: [M, N, K, K]}

BOOK = {
    "slug": "the-three-bears", "prefix": "The_Three_Bears", "lang": "en",
    "title": "The Three Bears", "author": "Leo Tolstoy", "author_ru": "Лев Толстой", "year": 1875,
    "title_original": "Три медведя", "publication_note": "from the «New Primer» (Новая азбука), 1875",
    "source_note": "Text from ru.wikisource.org, after L. N. Tolstoy, Collected Works in 22 volumes, Moscow, 1982, vol. 10.",
    "translated_from": "the Russian original",
    "glossary": [
        ["Mikhail Ivanych", "the father bear; Russians often call a bear Misha, short for Mikhail (say mee-kha-EEL ee-VAH-nitch)."],
        ["Nastasya Petrovna", "the mother bear (say nas-TAH-sya pe-TROV-na)."],
        ["Mishutka, Mishenka", "two loving pet names for the little bear cub, “little Misha”."],
        ["she-bear", "a mother bear, a female bear."],
        ["supped", "ate soup with a spoon."],
    ],
    "thumb_art": "4b_tasting", "thumb_position": "50% 50%", "thumb_sub": "A TALE FOR CHILDREN<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#2f6a8a", "#8cc47c"],
    "summary": "A little girl gets lost in the forest and finds a house with three bowls, three chairs and three beds. Leo Tolstoy's telling of the old tale, for the youngest listeners.",
    "site_description": "A little girl gets lost in the forest and comes to a little house. On the table stand three bowls of soup, by the table three chairs, in the bedroom three beds. She tries them all, and falls asleep in the smallest bed, and then the three bears come home. Leo Tolstoy's short telling of the old tale, written for his New Primer, for children and for listening together.",
    "tags": ["Tolstoy", "Leo Tolstoy", "The Three Bears", "Goldilocks", "fairy tale", "bedtime story", "children's audiobook", "audiobook",
             "full cast audiobook", "Russian literature", "public domain", "English audiobook"],
    "hashtags": "#fairytale #bedtimestory #audiobook #Tolstoy #publicdomain", "playlist": "PLVuswr3XMg9E",
    "ru": {
        "title": "Три медведя", "author": "Лев Толстой",
        "note": "Сказка из «Новой азбуки» в издании для чтения с иллюстрациями.",
        "source_note": "Текст с ru.wikisource.org, по изданию: Л. Н. Толстой, Собрание сочинений в 22 томах, М.: Художественная литература, 1982, т. 10.",
        "contents": "Содержание", "back": "О тексте",
        "small": "Текст сказки находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания.",
        "description": "Девочка заблудилась в лесу и пришла к домику. На столе три чашки с похлебкой, у стола три стула, в спальне три кровати. Она всё перепробовала и уснула в самой маленькой кроватке, а тут вернулись три медведя. Сказка Льва Толстого для самых маленьких.",
        "thumb_sub": "СКАЗКА ДЛЯ ДЕТЕЙ<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#сказка #аудиокнига #длядетей #Толстой #тримедведя",
        "tags": ["Толстой", "Лев Толстой", "Три медведя", "сказка для детей", "сказка на ночь", "аудиокнига для детей", "аудиосказка", "слушать сказку"],
    },
}
VOICES = {"NARRATOR": "Sulafat", "MIKHAIL": "Algenib", "NASTASYA": "Despina", "MISHUTKA": "Leda"}

build(BOOK, "bears", PARTS, EN, False, SCENES, FIGURES, SPEECH, VOICES, VOICES,
      "The Three Bears. A tale by Leo Tolstoy.", "Три медведя. Лев Толстой.")

#!/usr/bin/env python3
"""The Sparrow (I. S. Turgenev, from «Poems in Prose», 1878): our own English translation, parts, scenes, book.json."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-tale-of-the-fisherman-and-the-fish"))
import make_art_sparrow  # noqa: F401  (registers the pictures)
from kids_inputs import build

EN = [
"I was coming home from hunting and walking along an avenue in the garden. My dog was running ahead of me.",
"Suddenly he slowed his steps and began to creep forward, as if he had scented game in front of him.",
"I looked along the avenue and saw a young sparrow, with yellow round his beak and down on his head. He had fallen out of the nest (the wind was shaking the birches of the avenue hard) and sat without moving, helplessly spreading his little wings, which had only just begun to grow.",
"My dog was slowly drawing near him, when all at once, tearing himself from a tree close by, an old black-breasted sparrow dropped like a stone right in front of the dog's very muzzle, and, all ruffled, quite beside himself, with a desperate and pitiful cheeping, hopped a couple of times towards the open, toothy jaws.",
"He had flung himself down to save, he shielded his child with his own body... but all of his little body was trembling with terror, his small voice grew wild and hoarse, he was almost fainting, he was sacrificing himself!",
"What an enormous monster the dog must have seemed to him! And still he could not stay sitting on his high, safe branch... A force stronger than his own will threw him down from it.",
"My Trezor stopped, and backed away... It seemed that he, too, recognised that force.",
"I made haste to call off the abashed dog, and went away, full of reverence.",
"Yes; do not laugh. I felt reverence before that small heroic bird, before the impulse of its love.",
"Love, I thought, is stronger than death and the fear of death. Only by it, only by love, does life hold together and move on.",
]

PARTS = [
    ("I", "In the Garden Avenue", "В аллее сада", "1_alley", [1, 2, 3, 4]),
    ("II", "Stronger than Death", "Сильнее смерти", "5_shield", [5, 6, 7, 8, 9, 10]),
]
SCENES = [(1, 1, "1_alley"), (2, 1, "2_creeping"), (3, 1, "3_chick"), (4, 1, "4_swoop"), (5, 1, "5_shield"), (6, 1, "6_branch"),
          (7, 1, "7_back"), (8, 1, "8_away"), (9, 1, "9_reverence"), (10, 1, "10_love")]
FIGURES = [
    (3, None, "3_chick", "A young sparrow who has fallen from the nest.", "Молодой воробей, упавший из гнезда."),
    (4, None, "4_swoop", "The father sparrow drops down like a stone.", "Старый воробей камнем падает вниз."),
    (7, None, "7_back", "Trezor stops and backs away.", "Трезор остановился и попятился."),
    (10, None, "10_love", "Only by love does life hold together.", "Только любовью держится жизнь."),
]

BOOK = {
    "slug": "the-sparrow", "prefix": "The_Sparrow", "lang": "en",
    "title": "The Sparrow", "author": "Ivan Turgenev", "author_ru": "Иван Тургенев", "year": 1878,
    "title_original": "Воробей", "publication_note": "one of the «Poems in Prose», written in April 1878, first published in 1882",
    "source_note": "Text from ru.wikisource.org, from I. S. Turgenev's «Poems in Prose».",
    "translated_from": "the Russian original",
    "glossary": [
        ["avenue", "here, a path in a garden with trees planted along both sides."],
        ["game", "wild birds and animals that hunters look for."],
        ["down", "the very soft little feathers of a baby bird."],
        ["Trezor", "the name of the dog (say tre-ZOR)."],
        ["reverence", "a deep, quiet respect."],
        ["abashed", "feeling shy and a little ashamed."],
        ["poem in prose", "a very short piece written like a story, but with the feeling of a poem."],
    ],
    "thumb_art": "5_shield", "thumb_position": "50% 50%", "thumb_sub": "A SHORT TALE FOR CHILDREN<br>AUDIOBOOK",
    "cover_bg": ["#2f5a8a", "#9ad088"],
    "summary": "A baby sparrow falls from the nest, a big dog creeps near, and a small old bird drops from the tree to shield him. Turgenev's famous poem in prose about the courage of love.",
    "site_description": "Coming home from hunting, a man sees his dog creeping towards a baby sparrow that has fallen from the nest. Then an old sparrow drops from the tree and stands before the dog to save his child. Turgenev's famous poem in prose about courage and love, very short, for children and for reading together.",
    "tags": ["Turgenev", "Ivan Turgenev", "The Sparrow", "poem in prose", "story for children", "bedtime story", "children's audiobook", "audiobook",
             "Russian literature", "public domain", "English audiobook"],
    "hashtags": "#Turgenev #audiobook #storiesforchildren #publicdomain", "playlist": "PLVuswr3XMg9E",
    "ru": {
        "title": "Воробей", "author": "Иван Тургенев",
        "note": "Стихотворение в прозе в издании для чтения с иллюстрациями.",
        "source_note": "Текст с ru.wikisource.org, из «Стихотворений в прозе» И. С. Тургенева.",
        "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания.",
        "description": "Охотник видит, как его собака крадётся к птенцу, выпавшему из гнезда. И тут старый воробей камнем падает перед самой её мордой, чтобы спасти своё детище. Знаменитое стихотворение в прозе Тургенева о смелости и любви.",
        "thumb_sub": "РАССКАЗ ДЛЯ ДЕТЕЙ<br>АУДИОКНИГА", "hashtags": "#Тургенев #аудиокнига #длядетей #воробей",
        "tags": ["Тургенев", "Иван Тургенев", "Воробей", "стихотворения в прозе", "рассказ для детей", "аудиокнига для детей", "слушать рассказ"],
    },
}
VOICES = {"NARRATOR": "Algieba"}

build(BOOK, "sparrow", PARTS, EN, False, SCENES, FIGURES, {}, VOICES, VOICES,
      "The Sparrow. By Ivan Turgenev.", "Воробей. Иван Тургенев.")

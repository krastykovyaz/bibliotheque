#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V"]
EN = ["Invitation to Tea", "The Dark Room", "Who Is She?", "On the March", "The River"]
RU = ["Приглашение на чай", "Темная комната", "Кто же она?", "В походе", "Река"]
ART = ["01_rider", "06_dance", "12_billet", "15_march", "20_return"]
ALT = {
    "01_rider": "A May sunset in a village: a man in civilian clothes on a small dancing dun horse lifts his hat to artillery officers, with guns and a yellow church behind",
    "02_barns": "Officers walking in the dusk between stone barns with red roofs towards the lighted windows of a manor house",
    "03_stairs": "A grey-bearded host in a black coat greets the officers at the foot of a carpeted staircase; a tall lady waits above",
    "04_tea": "A long tea table with a samovar and decanters: officers, ladies and a red-haired young man; a blue room beyond",
    "05_ryabovich": "A small officer with spectacles and lynx-like whiskers, the lights and faces of the room blurred behind him",
    "06_dance": "A ballroom with open windows full of lilac and roses; couples waltzing while one officer stands by the door",
    "07_billiards": "Officers and a young man round a billiard table under a green lamp; one officer stands apart",
    "08_dark_room": "A dark room with an open window, a bright crack of light at a door and the shape of an officer in spectacles",
    "09_kiss": "Two dark shapes against a moonlit window with lilac: a woman reaches up with her arms round a man's neck",
    "10_supper": "A supper table by candlelight; above it, in the officer's thoughts, three young women's faces",
    "11_river_night": "Officers on a river path under the stars, a nightingale singing in a bush and a red light on the far bank",
    "12_billet": "In a log hut by candlelight one officer lies in bed, another stretches and paces, a third reads a thick journal",
    "13_morning": "A red-bearded commander looks in at the window of the hut in the morning sun",
    "14_leaving": "An officer on horseback before a sunlit river, a yellow church and a manor house with the blinds down",
    "15_march": "A column of guns, horses and riders stretching away in the dust between green fields",
    "16_daydream": "A straight avenue of young birches strewn with yellow sand, and a girl in white whose face cannot be made out",
    "17_general": "A general in a carriage with a pair of white horses stops beside saluting officers in a cloud of dust",
    "18_tent": "Three officers at supper round a trunk in front of a tent, with beer and a candle",
    "19_camp": "Morning in camp: an orderly pours cold water for an officer washing, rows of tents behind",
    "20_return": "An August sunset: the officer rides back towards the church, the house, the river and a dovecote with circling pigeons",
    "21_square": "The dark empty square by the churchyard fence, three soldiers on the road and a lone officer",
    "22_bathhouse": "A man on a little bridge by a bathing shed with white sheets on the rails, a red moon rising over the river",
    "23_water": "The red moon's reflection broken into pieces by the running water",
    "24_alone": "An officer lying in bed in a dark hut, his spectacles beside him, a candle and a red moon in the window",
}
FOCUS = {"01_rider": [[0.62, 0.55], [0.1, 0.8], [0.87, 0.75]], "02_barns": [[0.5, 0.4], [0.5, 0.75], [0.15, 0.55]],
         "03_stairs": [[0.4, 0.65], [0.85, 0.25], [0.85, 0.75]], "04_tea": [[0.25, 0.55], [0.5, 0.6], [0.82, 0.4]],
         "05_ryabovich": [[0.48, 0.4], [0.12, 0.65], [0.82, 0.55]], "06_dance": [[0.4, 0.65], [0.15, 0.7], [0.85, 0.65]],
         "07_billiards": [[0.45, 0.55], [0.85, 0.75], [0.18, 0.4]], "08_dark_room": [[0.6, 0.65], [0.88, 0.45], [0.2, 0.5]],
         "09_kiss": [[0.5, 0.5], [0.58, 0.25], [0.4, 0.85]], "10_supper": [[0.5, 0.75], [0.2, 0.28], [0.8, 0.28]],
         "11_river_night": [[0.35, 0.8], [0.78, 0.75], [0.75, 0.5]], "12_billet": [[0.38, 0.65], [0.76, 0.6], [0.12, 0.75]],
         "13_morning": [[0.5, 0.4], [0.15, 0.82], [0.72, 0.65]], "14_leaving": [[0.5, 0.75], [0.27, 0.45], [0.65, 0.45]],
         "15_march": [[0.72, 0.52], [0.3, 0.8], [0.85, 0.68]], "16_daydream": [[0.5, 0.65], [0.5, 0.3], [0.25, 0.7]],
         "17_general": [[0.6, 0.7], [0.3, 0.65], [0.85, 0.7]], "18_tent": [[0.5, 0.65], [0.32, 0.65], [0.7, 0.65]],
         "19_camp": [[0.55, 0.65], [0.2, 0.7], [0.85, 0.3]], "20_return": [[0.65, 0.65], [0.4, 0.55], [0.82, 0.3]],
         "21_square": [[0.5, 0.7], [0.4, 0.45], [0.85, 0.65]], "22_bathhouse": [[0.55, 0.65], [0.18, 0.55], [0.8, 0.45]],
         "23_water": [[0.5, 0.5], [0.3, 0.3], [0.75, 0.75]], "24_alone": [[0.45, 0.72], [0.8, 0.28], [0.22, 0.65]]}
FX = {"12_billet": "flicker", "18_tent": "flicker", "24_alone": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org, after the Complete Works of Chekhov (30 volumes), vol. 6, 1976; two evident misprints are corrected. "
          "The author does not divide the story: the five parts and their titles were made for this edition. New English translation for this edition.")
SRC_RU = ("Текст из русской Викитеки по Полному собранию сочинений и писем А. П. Чехова в 30 томах, том 6 (1976); исправлены две явные опечатки. "
          "У автора рассказ не делится на части: пять частей и их названия сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "the-kiss",
    "prefix": "The_Kiss",
    "lang": "en",
    "title": "The Kiss",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1887,
    "title_original": "Поцелуй",
    "publication_note": "first published in «Новое время», 15 December 1887",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "scenes": scenes,
    "figures": [
        {"part": "I", "after": 16, "art": "04_tea", "caption": "Tea at the von Rabbeks'.", "caption_ru": "Чай у фон Раббеков."},
        {"part": "II", "after": 6, "art": "08_dark_room", "caption": "A completely dark room, and the crack of a door.", "caption_ru": "Совершенно темная комната и дверная щель."},
        {"part": "II", "after": 18, "art": "11_river_night", "caption": "The way home along the river.", "caption_ru": "Дорога домой берегом реки."},
        {"part": "IV", "after": 7, "art": "17_general", "caption": "The brigade general on the road.", "caption_ru": "Бригадный генерал на дороге."},
        {"part": "V", "after": 8, "art": "22_bathhouse", "caption": "The red moon on the river.", "caption_ru": "Красная луна на реке."},
    ],
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["battery, brigade", "an artillery brigade here has six batteries of four guns each, all drawn by horses."],
        ["staff captain", "an officer's rank between lieutenant and captain."],
        ["verst", "about 1.07 kilometres."],
        ["Plevna", "a town in Bulgaria, besieged in the Russo-Turkish War of 1877."],
        ["Empress Eugénie", "the wife of Napoleon III of France."],
        ["The Messenger of Europe", "«Вестник Европы», a thick, serious monthly review."],
        ["orderly", "a soldier who serves an officer."],
        ["limber", "the two-wheeled cart to which a gun is hitched."],
        ["splinter bar", "the wooden bar to which the traces are fastened; at the command, the crew helps to hold the gun going downhill."],
        ["Kovno", "now Kaunas, in Lithuania."],
        ["“suburb”", "the poor outskirts of a town, where the officers went in search of women."],
        ["Fontryabkin", "the orderly's mangling of the name von Rabbek."]],
    "thumb_art": "09_kiss",
    "thumb_position": "50% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#121736", "#172420"],
    "summary": "An artillery brigade stops for the night in a village, and the officers are invited to tea at the manor. In a dark room the shyest of them is kissed by a woman who has mistaken him for someone else.",
    "site_description": "A May evening. The officers of an artillery brigade on its way to camp are invited to tea by a retired general. Staff Captain Ryabovich, small, stooping, spectacled, \"the most colourless officer in the whole brigade\", loses his way in the house, and in a dark room a woman he never sees throws her arms round his neck and kisses him by mistake. All summer he lives on that one moment. Chekhov's story of 1887 is among the finest he wrote: about loneliness, imagination and how much a person can build out of almost nothing.",
    "tags": ["Chekhov", "Anton Chekhov", "The Kiss", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Поцелуй",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1887 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Майский вечер. Офицеров артиллерийской бригады, идущей в лагерь, приглашает на чай отставной генерал. Штабс-капитан Рябович, маленький, сутуловатый, в очках, «самый бесцветный офицер во всей бригаде», сбивается с дороги в чужом доме, и в темной комнате незнакомая женщина, обознавшись, обнимает и целует его. Всё лето он живет одной этой минутой. Рассказ Чехова 1887 года — один из лучших у него: об одиночестве, о воображении и о том, как много человек может построить почти из ничего.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Чехов #аудиокнига #русскаяклассика #поцелуй #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Поцелуй", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) and set(ART) <= used and set(FX) <= used and set(FOCUS) == used, (used ^ set(PICTURES))
assert all(f["art"] in used for f in B["figures"])
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")

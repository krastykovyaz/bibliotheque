#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json, sys
sys.dont_write_bytecode = True
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V"]
EN = ["The Cellar", "Tanya", "The Soldier", "The Wager", "The Yard"]
RU = ["Подвал", "Таня", "Солдат", "Спор", "Двор"]
ART = ["02_oven", "06_doorway", "10_soldier_door", "14_peel", "17_silence"]
ALT = {
    "01_cellar_window": "A three-storey brick house in the snow, and at its foot a barred cellar window in a damp pit, men working inside by firelight",
    "02_oven": "A huge brick oven like the head of a monster, with fire in its jaws and two black vents for eyes; a baker with his peel and a steaming cauldron",
    "03_table": "Dark figures facing one another across a long table, rolling dough into pretzels",
    "04_song": "The men singing in the cellar, and above them a sunlit road leading far away with one small figure on it",
    "05_little_window": "A girl's rosy smiling face at the little window of the cellar door",
    "06_doorway": "Tanya in the open door above four steps, pretzels in her apron, the men looking up at her",
    "07_stairs": "Tanya on an outside stair in the yard with a bundle of firewood, two workmen calling up to her",
    "08_shirt": "A workman holding out a torn shirt; Tanya in the doorway shuts her eyes and lifts her chin",
    "09_bun_bakery": "On one side of a wall a bright bun bakery with bakers in white, on the other the dark cellar",
    "10_soldier_door": "The soldier in white cap and flowered blue waistcoat on the threshold, frosty air swirling at his feet",
    "11_flour_sack": "The soldier sitting on a sack of flour, showing off his bare arm to the workmen",
    "12_embroideresses": "The soldier strolling in the snowy yard among the embroideresses in their hats and coats",
    "13_soldier_laughs": "The soldier on a bench laughing loudly and slapping his knees, the men standing with heads down",
    "14_peel": "The baker swinging up his long peel, the soldier backing away from him",
    "15_argument": "The workmen arguing hotly round the table, their shadows large on the wall",
    "16_waiting": "Morning in the cellar: the baker and the men glancing up at the empty little window in the door",
    "17_silence": "Tanya, pale, at the foot of the steps before a silent crowd of dark figures",
    "18_cracks": "The men crowded in the passage, looking out through the cracks of a plank wall",
    "19_rain": "The soldier walking across the yard in the rain, away from the cellar storeroom",
    "20_ring": "Tanya standing alone in the rainy yard inside a ring of dark shouting figures",
    "21_walks_away": "Tanya, upright, putting her hair straight as she walks out of the circle; the men stand with heads hung",
    "22_pit": "The men at the table in the dim cellar again, rain on the little empty window",
}
FOCUS = {"01_cellar_window": [[0.5, 0.8], [0.4, 0.2], [0.72, 0.4]], "02_oven": [[0.5, 0.55], [0.22, 0.65], [0.83, 0.65]],
         "04_song": [[0.42, 0.25], [0.3, 0.72], [0.85, 0.7]], "05_little_window": [[0.5, 0.52], [0.12, 0.7], [0.87, 0.7]],
         "06_doorway": [[0.5, 0.38], [0.2, 0.65], [0.82, 0.65]], "07_stairs": [[0.57, 0.45], [0.15, 0.75], [0.75, 0.3]],
         "08_shirt": [[0.65, 0.38], [0.45, 0.7], [0.12, 0.7]], "09_bun_bakery": [[0.22, 0.65], [0.75, 0.7], [0.5, 0.4]],
         "10_soldier_door": [[0.5, 0.35], [0.18, 0.7], [0.82, 0.7]], "11_flour_sack": [[0.48, 0.4], [0.22, 0.7], [0.75, 0.7]],
         "12_embroideresses": [[0.5, 0.65], [0.28, 0.65], [0.85, 0.88]], "14_peel": [[0.45, 0.35], [0.7, 0.65], [0.2, 0.7]],
         "17_silence": [[0.5, 0.48], [0.2, 0.65], [0.8, 0.65]], "19_rain": [[0.47, 0.62], [0.82, 0.65], [0.3, 0.25]],
         "20_ring": [[0.5, 0.65], [0.2, 0.7], [0.8, 0.7]], "21_walks_away": [[0.5, 0.45], [0.2, 0.7], [0.8, 0.7]]}
FX = {**{a: "snow" for a in ("01_cellar_window", "12_embroideresses")}, **{a: "rain" for a in ("19_rain", "20_ring", "21_walks_away")},
      **{a: "flicker" for a in ("02_oven", "03_table", "04_song", "13_soldier_laughs", "15_argument", "16_waiting", "22_pit")}}
FIGURES = [
    {"part": "I", "after": 5, "art": "04_song", "caption": "All twenty-six are singing", "caption_ru": "Поют все двадцать шесть"},
    {"part": "III", "after": 13, "art": "11_flour_sack", "caption": "The soldier and the sack of flour", "caption_ru": "Солдат на мешке с мукой"},
    {"part": "IV", "after": 39, "art": "15_argument", "caption": "A loud, lively talk broke out", "caption_ru": "Поднялся оживленный, громкий говор"},
    {"part": "V", "after": 25, "art": "19_rain", "caption": "It was a very dreary day", "caption_ru": "Очень скучный день"},
]

SRC_EN = ("Russian text from ilibrary.ru (https://ilibrary.ru/text/494/; the 1975 edition of the Library of World Literature), compared with the copy "
          "on Russian Wikisource; two evident misprints are corrected. The author calls the story a poem. He does not number or name any parts: "
          "the five parts and their titles were made for this edition.")
SRC_RU = ("Текст с ilibrary.ru (https://ilibrary.ru/text/494/; по изданию: Библиотека всемирной литературы, 1975), сверен с копией в русской Викитеке; "
          "исправлены две явные опечатки. Автор назвал это произведение поэмой. У него нет нумерованных и названных частей: пять частей и их названия "
          "сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "twenty-six-men-and-a-girl",
    "prefix": "Twenty_Six_Men_and_a_Girl",
    "lang": "en",
    "title": "Twenty-six Men and a Girl",
    "author": "Maxim Gorky",
    "author_ru": "Максим Горький",
    "year": 1899,
    "title_original": "Двадцать шесть и одна",
    "publication_note": "first published in the journal «Жизнь», 1899, December",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "scenes": scenes,
    "art_alt": ALT,
    "figures": FIGURES,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["pretzels", "in Russian krendeli: bread shaped into a knot, scalded in boiling water and then baked."],
        ["ring biscuits", "sushki, small hard rings of the same kind of dough."],
        ["peel", "the long wooden shovel with which a baker puts bread into the oven and takes it out."],
        ["little convicts", "Tanya's teasing name for the men behind their barred windows; at that time “convict” was also a word of pity."],
        ["bast shoes", "shoes plaited from the inner bark of trees, worn by the poorest."],
        ["gold embroidery", "needlework in gold thread, for church vestments and uniforms; the girls worked and often lived at the shop."],
        ["the soldier", "a man who has served his time in the army and now works as a baker."],
        ["God help your work", "the customary greeting to people at work."],
        ["pood", "about 16 kilograms; fourteen poods of dough are well over 200 kilograms."],
        ["Tanyushka, Tanka", "forms of Tanya: the first tender, the second careless or rude."],
        ["Lidka, Grushka", "careless forms of the names Lidia and Agrafena."],
        ["Pavel", "the pretzel baker, the only one of the men who is named."]],
    "thumb_art": "06_doorway",
    "thumb_position": "50% 50%",
    "thumb_sub": "A POEM IN PROSE<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#150e14", "#1a0f0f"],
    "summary": "Twenty-six men make pretzels from morning till night in a cellar where the sun never comes. The one bright thing in their lives is Tanya, a sixteen-year-old girl who calls at the door every morning. Then a swaggering new baker arrives upstairs, and the men make her the stake in a wager.",
    "site_description": "Twenty-six men are shut in a damp cellar, kneading dough from before dawn till late at night. They have nothing to love but Tanya, a sixteen-year-old housemaid who comes every morning to the little window in their door and asks for hot pretzels. When a handsome soldier boasts that no woman can resist him, the men goad him on to try, to see whether their idol will stand. Gorky, who had himself worked in such a bakery in Kazan, called this story of 1899 a poem. It is one of his finest: about hard labour, about worship, and about the cruelty of a crowd. For adult readers: it contains coarse talk, a seduction and a scene of public abuse.",
    "tags": ["Gorky", "Maxim Gorky", "Twenty-six Men and a Girl", "26 Men and a Girl", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Gorky #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Двадцать шесть и одна",
        "author": "Максим Горький",
        "names": dict(zip(K, RU)),
        "note": "Поэма. 1899 год. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Двадцать шесть человек заперты в сыром подвале и с раннего утра до ночи месят тесто. Любить им некого, кроме Тани, шестнадцатилетней горничной, которая каждое утро заглядывает в окошко их двери и просит горячих кренделей. Когда щеголеватый солдат хвалится, что ни одна женщина перед ним не устоит, они сами подзадоривают его: выдержит ли их божок? Горький, сам работавший в такой пекарне в Казани, назвал эту вещь 1899 года поэмой. Это один из лучших его рассказов — о каторжном труде, о поклонении и о жестокости толпы. Для взрослых читателей: в нём грубые разговоры, соблазнение и сцена публичной травли.",
        "thumb_sub": "ПОЭМА<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Горький #аудиокнига #русскаяклассика #двадцатьшестьиодна #общественноедостояние",
        "tags": ["Горький", "Максим Горький", "Двадцать шесть и одна", "26 и одна", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) and set(ART) <= used and set(FX) <= used and set(FOCUS) <= used and {f["art"] for f in FIGURES} <= used, (used ^ set(PICTURES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")

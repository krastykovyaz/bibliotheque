#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from art_parts3 import PICTURES

P = "Bezhin_Meadow"
K = ["I", "II", "III", "IV", "V"]
EN = ["The Wrong Road", "Five Boys", "The Mill and the Mermaid", "Omens", "Before Dawn"]
RU = ["Заблудился", "Пятеро мальчиков", "Рольня и русалка", "Предвиденье", "Перед рассветом"]
ALT = {
    "01_july_day": "A July morning: a low sun behind a long narrow cloud, round golden-grey clouds like islands, strips of rye and buckwheat, a dust whirl on the road, a hunter with his setter",
    "02_dusk_hill": "Dusk: a hunter and his dog on a hill above a misty valley, a dark wall of aspens, bats in the sky",
    "03_hollow": "A starry night: a round ploughed hollow with white stones gathered like conspirators, a hunter and his dog on the mound above",
    "04_cliff": "From a black cliff the hunter sees a vast dim plain, a steel-bright river and two small fires with figures round them",
    "05_herd": "At evening peasant boys race bareheaded on horseback in a yellow cloud of dust, a shaggy sorrel in front",
    "06_fire": "Two fires on the meadow at night, boys and white dogs round them, horses' heads coming out of the dark, the hunter lying under a bush",
    "07_boys": "The five boys round the fire: Fedya propped on his elbow, Ilyusha squinting, little Kostya, big-headed Pavlusha at the kettle, Vanya under his mat",
    "08_mill": "A night paper-mill with a great wheel, a pale figure at the lit window and three boys peering from the door",
    "09_rusalka": "A moonlit forest: a pale mermaid with green hair beckons from a branch, the carpenter Gavrila dozes below",
    "10_potatoes": "The boys at the fire with the steaming kettle and potatoes, Vanya asleep under his mat",
    "11_lamb": "A huntsman on a horse on the dam at night holding a white lamb with glowing eyes and bared teeth, a drowned man's grave beside him",
    "12_wolf": "Pavlusha gallops bareback into the firelight after the dogs, two yellow eyes in the dark",
    "13_barin": "A pale ghost of the old master searching the ground by the pond, old Trofimych with a lantern speaking to him",
    "14_porch": "Granny Ulyana in the church porch at night, the spirits of those who will die passing on the road",
    "15_dove": "A white dove flies into the glow of the fire above the faces of the boys",
    "16_trishka": "An eclipse over a village: panic everywhere, and the cooper Vavila walking down the hill with a jug on his head",
    "17_heron": "A heron flying low over a dark river under the Milky Way, a far fire on the bank",
    "18_leshy": "A great shaggy wood-demon with glowing eyes behind a tree, a lost peasant circling a glade",
    "19_vanya": "Little Vanya looks up from under his mat at the stars that swarm like bees, the boys lie round the fire",
    "20_river": "Pavlusha goes down to the river with the kettle, the dogs following, the fire and the boys far behind",
    "21_feklista": "At sunset a mother lies on the river bank where her son drowned, his little cap floating on the water",
    "22_voice": "Pavlusha crouches at the water's edge, a pale face seeming to rise under the ripples",
    "23_night": "Late night: the fire sinks, the boys sleep, horses lie down and curlews fly across the stars",
    "24_dawn": "Grey dawn: the boys asleep round the smouldering fire, Pavlusha half raised, the hunter coming up to them",
    "25_morning": "Sunrise over the wet meadow, the hunter and his dog going home along the river, the herd galloping past",
}
FOCUS = {n: v for n, v in {
    "01_july_day": [[0.2, 0.5], [0.8, 0.35], [0.4, 0.88]], "02_dusk_hill": [[0.2, 0.5], [0.8, 0.3], [0.5, 0.75]], "03_hollow": [[0.6, 0.85], [0.82, 0.55], [0.5, 0.3]],
    "04_cliff": [[0.6, 0.85], [0.1, 0.4], [0.8, 0.5]], "05_herd": [[0.7, 0.85], [0.5, 0.82], [0.9, 0.7]], "06_fire": [[0.5, 0.85], [0.35, 0.85], [0.75, 0.75]],
    "07_boys": [[0.28, 0.8], [0.5, 0.65], [0.8, 0.78]], "08_mill": [[0.24, 0.5], [0.67, 0.65], [0.37, 0.8]], "09_rusalka": [[0.58, 0.55], [0.3, 0.9], [0.5, 0.2]],
    "10_potatoes": [[0.5, 0.65], [0.3, 0.8], [0.82, 0.85]], "11_lamb": [[0.55, 0.7], [0.2, 0.5], [0.8, 0.8]], "12_wolf": [[0.5, 0.65], [0.95, 0.8], [0.07, 0.72]],
    "13_barin": [[0.35, 0.8], [0.65, 0.75], [0.8, 0.15]], "14_porch": [[0.27, 0.78], [0.65, 0.88], [0.5, 0.35]], "15_dove": [[0.5, 0.45], [0.2, 0.88], [0.8, 0.88]],
    "16_trishka": [[0.5, 0.2], [0.5, 0.75], [0.8, 0.8]], "17_heron": [[0.52, 0.34], [0.2, 0.7], [0.8, 0.8]], "18_leshy": [[0.57, 0.4], [0.2, 0.9], [0.8, 0.15]],
    "19_vanya": [[0.5, 0.95], [0.2, 0.9], [0.7, 0.2]], "20_river": [[0.6, 0.9], [0.17, 0.85], [0.8, 0.85]], "21_feklista": [[0.55, 0.93], [0.17, 0.8], [0.5, 0.3]],
    "22_voice": [[0.7, 0.9], [0.33, 0.8], [0.5, 0.25]], "23_night": [[0.5, 0.93], [0.3, 0.3], [0.85, 0.8]], "24_dawn": [[0.55, 0.9], [0.9, 0.85], [0.3, 0.9]],
    "25_morning": [[0.2, 0.9], [0.8, 0.88], [0.7, 0.5]]}.items()}
FX = {n: "flicker" for n in ("06_fire", "07_boys", "10_potatoes", "15_dove", "19_vanya", "23_night", "12_wolf")}

SRC_EN = ("Russian text from ru.wikisource.org (Turgenev's A Sportsman's Sketches, Sovremennik 1851), compared word for word with az.lib.ru and rvb.ru (Complete Works, vol. 3); "
          "six obvious misprints of the Wikisource copy were mended and four paragraph breaks restored from the other copies. The author does not divide the story: the five parts and their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки («Записки охотника», «Современник», 1851), сверен слово в слово с az.lib.ru и rvb.ru (Полное собрание сочинений, т. 3); "
          "исправлены очевидные опечатки списка Викитеки и восстановлены четыре абзацных отступа по другим спискам. У автора рассказ не делится на части: пять частей и их названия сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "bezhin-meadow",
    "prefix": P,
    "lang": "en",
    "title": "Bezhin Meadow",
    "author": "Ivan Turgenev",
    "author_ru": "Иван Тургенев",
    "year": 1851,
    "title_original": "Бежин луг",
    "publication_note": "first published in the magazine «Современник», 1851; from A Sportsman's Sketches (Записки охотника)",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_july_day", "II": "06_fire", "III": "08_mill", "IV": "11_lamb", "V": "17_heron"},
    "figures": [
        {"part": "I", "after": 2, "art": "02_dusk_hill", "caption": "Off the road at dusk", "caption_ru": "Сумерки, и дорога потеряна"},
        {"part": "I", "after": 6, "art": "04_cliff", "caption": "Two little fires below", "caption_ru": "Два огонька внизу"},
        {"part": "II", "after": 4, "art": "07_boys", "caption": "The five boys", "caption_ru": "Пятеро мальчиков"},
        {"part": "III", "after": 21, "art": "09_rusalka", "caption": "The mermaid on the branch", "caption_ru": "Русалка на ветке"},
        {"part": "III", "after": 32, "art": "10_potatoes", "caption": "“The potatoes are done”", "caption_ru": "«Картошки сварились»"},
        {"part": "IV", "after": 15, "art": "13_barin", "caption": "The master who walks at Varnavitsy", "caption_ru": "Покойный барин на Варнавицах"},
        {"part": "IV", "after": 31, "art": "15_dove", "caption": "The white dove", "caption_ru": "Белый голубок"},
        {"part": "IV", "after": 42, "art": "16_trishka", "caption": "Trishka comes!", "caption_ru": "Тришка идёт!"},
        {"part": "V", "after": 12, "art": "18_leshy", "caption": "The wood-demon", "caption_ru": "Леший"},
        {"part": "V", "after": 20, "art": "19_vanya", "caption": "“God's little stars”", "caption_ru": "«Божьи звездочки»"},
        {"part": "V", "after": 48, "art": "21_feklista", "caption": "Feklista by the river", "caption_ru": "Феклиста на берегу"},
        {"part": "V", "after": 74, "art": "25_morning", "caption": "Morning", "caption_ru": "Утро"},
    ],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["Bezhin Meadow", "a real meadow near the author's estate in Tula province; the story is set in the Chern district."],
        ["versts", "a verst is about 1.07 kilometres."],
        ["black grouse", "a game bird (Russian teterev), shot in autumn and late summer."],
        ["house-spirit (domovoi)", "in village belief the unseen spirit that lives in a house or a mill and may be heard at night."],
        ["vat-house (rolnya)", "Turgenev's own note: the building at a paper-mill, by the dam under the wheel, where paper is scooped out in vats; the boys work as “smoothers” (lisovshchiki), who smooth and scrape the paper. The “mould” is the sieve with which the paper is scooped, and the “race” is where the water runs to the wheel."],
        ["mermaid (rusalka)", "a female water-spirit, often the soul of a drowned girl, who lures men to the water; she fears the sign of the cross."],
        ["settlement", "a village near the manor, where craftsmen lived."],
        ["Parents' Saturday", "a Saturday on which the Orthodox Church remembers the dead; people visit graves."],
        ["herb-of-breaking (razryv-trava)", "a herb of folk belief that breaks locks and chains, so that a bound spirit could be set free."],
        ["the heavenly portent", "the peasants' name for a solar eclipse, which they took for a sign of the end of the world."],
        ["Trishka", "Turgenev's note: a figure of folk belief, a cunning deceiver of the last days, echoing the legend of the Antichrist."],
        ["wood-demon (leshy)", "the spirit of the forest, who leads travellers astray; the boys say he is dumb and only claps and crackles."],
        ["water-sprite (vodyanoy)", "the spirit who lives in a river or pool and drags the careless under water."],
        ["the pool (buchilo)", "Turgenev's note: a deep hole of spring water, left after the floods, that does not dry up even in summer; a bend in a ravine is a “sugibel”."],
        ["curlew", "a wading bird with a long curved bill and a whistling call; it migrates south in autumn."]],
    "thumb_art": "07_boys",
    "thumb_position": "50% 60%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#050a1c", "#1c2a52"],
    "summary": "Lost at night while shooting, a hunter comes upon five peasant boys guarding horses by a fire on Bezhin Meadow, and lies listening while they tell of house-spirits, mermaids, ghosts, the eclipse and the drowned Vasya, until the dawn.",
    "site_description": "A July day ends badly for a hunter who loses his way in the dusk and wanders over the dark fields of Tula province until he looks down from a cliff and sees two fires. Round them sit five peasant boys, Fedya, Pavlusha, Ilyusha, Kostya and little Vanya, who are guarding the horses for the night. Under the stars the hunter pretends to sleep and listens to their stories of the house-spirit in the paper-mill, the mermaid and the carpenter, the ghost of the old master, the day of the eclipse and the dead boy Vasya whose voice Pavlusha hears at the water. Written in 1851, this is one of the best-loved stories of Turgenev's A Sportsman's Sketches.",
    "tags": ["Turgenev", "Ivan Turgenev", "Bezhin Meadow", "A Sportsman's Sketches", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Turgenev #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Бежин луг",
        "author": "Иван Тургенев",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1851 года из «Записок охотника». Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Деление на части, названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Июльский день кончается для охотника бедой: в сумерках он сбивается с дороги и бродит по тёмным полям Тульской губернии, пока с обрыва не видит два огонька. Возле них сидят пятеро крестьянских мальчиков — Федя, Павлуша, Ильюша, Костя и маленький Ваня, — которые стерегут ночью табун. Охотник притворяется спящим и слушает их рассказы: о домовом на бумажной фабрике, о русалке и плотнике Гавриле, о покойном барине, о «предвиденье небесном» и об утонувшем Васе, голос которого слышит у воды Павлуша. Рассказ 1851 года из «Записок охотника».",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Тургенев #аудиокнига #русскаяклассика #бежинлуг #общественноедостояние",
        "tags": ["Тургенев", "Иван Тургенев", "Бежин луг", "Записки охотника", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) == set(FOCUS) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(PICTURES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")

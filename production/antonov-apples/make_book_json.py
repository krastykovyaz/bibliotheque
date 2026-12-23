#!/usr/bin/env python3
"""Writes book.json of the reading edition (no voices or video)."""
import json

K = ["I", "II", "III", "IV"]
EN = ["The Orchard", "The Village and the Aunt’s House", "The Hunt", "Late Autumn"]
RU = ["Сад", "Деревня и усадьба тётки", "Охота", "Поздняя осень"]
ALT = {
    "01_orchard": "An autumn orchard full of yellow apples: a peasant loads a cart beside the straw hut, a woman stands by a heap of apples",
    "02_night": "Night in the orchard: a watchman and a boy by the fire near the straw hut, the Pleiades and a falling star above, a distant train",
    "03_pond": "Early morning: a man stands on the bank of a misty pond with willows, a horse nearby, the huts of the village smoking",
    "04_old_woman": "An old woman by the porch of a brick hut with a thatched roof, a large stone lying near, an old man with a white beard",
    "05_manor": "A low old manor house with a very high thatched roof and columned porch among limes, willows and apple trees; dogs in the yard",
    "06_hunt": "Two riders with borzoi dogs and hounds go out under a grey sky past a thinned autumn wood",
    "07_hall": "The hunters’ hall: a black borzoi has climbed on to the table; the host in a crimson shirt raises his arm",
    "08_books": "A grey-haired man reads an old book in an armchair by the window; apples on the table, a cuckoo clock and portraits",
    "09_november": "A rider with a gun and a single dog on the bare November plain, dry snow in the wind, a village and telegraph poles",
    "10_threshing": "Threshing in the barn: girls in bright kerchiefs, a feeder by the drum, straw and chaff flying",
    "11_winter": "A snowy night: the lit windows of a small outbuilding where neighbours sit with a guitar",
}
book = {
    "slug": "antonov-apples", "prefix": "Antonov_Apples", "lang": "en", "title": "Antonov Apples", "author": "Ivan Bunin",
    "author_ru": "Иван Бунин", "year": 1900, "title_original": "Антоновские яблоки",
    "publication_note": "first published in 1900; the text here is that of the Complete Works, Petrograd: A. F. Marx, 1915, vol. 2",
    "source_note": "This English translation was made for this edition with AI (Claude) from the Russian original, paragraph for paragraph, "
                   "following the text of the Complete Works of 1915; Bunin later revised and shortened the story. The four parts are the author’s; their titles were made for this edition.",
    "translated_from": "the Russian original, with AI (Claude)",
    "rights_note": "Checked 2026-12-23. Ivan Bunin died on 8 November 1953, so the life+70 term ended on 31 December 2023; the text used was printed in Petrograd in 1915, "
                   "so it is also public domain in the United States (published before 1931). Russian Wikisource marks the page PD-RusEmpire. Source: "
                   "https://ru.wikisource.org/wiki/Антоновские_яблоки_(Бунин)/ПСС_1915_(ВТ:Ё). Longer national terms were not checked.",
    "parts": K, "names": dict(zip(K, EN)),
    "art": {"I": "01_orchard", "II": "05_manor", "III": "06_hunt", "IV": "09_november"},
    "figures": [
        {"part": "I", "after": 7, "art": "02_night", "caption": "Late at night in the orchard", "caption_ru": "Поздней ночью в саду"},
        {"part": "II", "after": 1, "art": "03_pond", "caption": "A morning at the pond", "caption_ru": "Утро на пруду"},
        {"part": "II", "after": 10, "art": "04_old_woman", "caption": "The old people of Vyselki", "caption_ru": "Старики из Выселок"},
        {"part": "III", "after": 7, "art": "07_hall", "caption": "In Arseny Semyonych’s hall", "caption_ru": "В зале у Арсения Семёныча"},
        {"part": "III", "after": 16, "art": "08_books", "caption": "Grandfather’s books", "caption_ru": "Дедовские книги"},
        {"part": "IV", "after": 10, "art": "10_threshing", "caption": "The threshing", "caption_ru": "Молотьба"},
        {"part": "IV", "after": 14, "art": "11_winter", "caption": "A winter evening on a lonely farmstead", "caption_ru": "Зимний вечер на глухом хуторе"},
    ],
    "art_alt": ALT,
    "glossary": [
        ["Antonov apples", "antonovka, an old Russian winter apple, yellow-green, sharp and very fragrant."],
        ["St Lawrence", "his feast is 10 August by the old calendar."],
        ["tarkhans", "travelling dealers who bought up orchard fruit and other produce."],
        ["when the honey is drawn off", "the peasant custom that at the pouring off of honey anyone may taste it."],
        ["freeholders", "odnodvortsy, small landholders who were legally between peasants and gentry."],
        ["Kholmogory cow", "a large northern breed of cattle."],
        ["chimneyless huts", "in Russian, huts heated “the black way”, the smoke going out through the door and windows."],
        ["St Peter’s tide", "the fast before the feast of St Peter and St Paul (29 June, old style)."],
        ["pears", "in Russian duli, a local word for a kind of pear."],
        ["apple names", "bel-barynya, borovinka and plodovitka are old Russian kinds of apple."],
        ["Kirghiz", "a small, hardy steppe horse."],
        ["Otryzh!", "a huntsman’s call to the hounds, ordering them off."],
        ["Zalivay", "a hound’s name, from its ringing cry."],
        ["“’Tis time…”", "lines on setting out to hunt, quoted by the host."],
        ["“Palestine”", "a jesting word for one’s native parts."],
    ],
    "thumb_art": "01_orchard", "cover_bg": ["#171c3a", "#3a2c1c"],
    "summary": "A writer in the city, his desk drawers full of Antonov apples, recalls the autumns of the Russian country estates and watches that life fade.",
    "site_description": "The scent of Antonov apples carries the narrator back to the autumns of his youth: the orchard with its watchmen’s hut, the rich village, his aunt’s old house, "
                        "the hunt with borzois and hounds, the books of his grandfathers. Ivan Bunin’s story of 1900 is a farewell to the life of the small country gentry, "
                        "in an English translation made with AI (Claude).",
    "tags": ["Bunin", "Ivan Bunin", "Antonov Apples", "Russian literature", "classic literature", "short story", "public domain"],
    "hashtags": "#Bunin #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Антоновские яблоки", "author": "Иван Бунин", "names": dict(zip(K, RU)),
        "note": "Рассказ 1900 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст по изданию: И. А. Бунин. Полное собрание сочинений. Пг.: Т-во А. Ф. Маркс, 1915. Т. 2 (по русской Викитеке, в современной орфографии). "
                       "Исправлены явные опечатки; позднее автор перерабатывал и сокращал рассказ. Четыре части принадлежат автору, их названия сделаны для этого издания.",
        "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Запах антоновских яблок возвращает рассказчика в осени его молодости: сад с шалашом, богатая деревня, старый дом тётки, охота с борзыми и гончими, "
                       "дедовские книги. Рассказ Ивана Бунина 1900 года — прощание с жизнью мелкопоместной России.",
        "hashtags": "#Бунин #русскаяклассика #АнтоновскиеЯблоки #общественноедостояние",
        "tags": ["Бунин", "Иван Бунин", "Антоновские яблоки", "русская классика", "рассказ"],
    },
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

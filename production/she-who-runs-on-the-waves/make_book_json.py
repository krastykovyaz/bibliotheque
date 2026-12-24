#!/usr/bin/env python3
"""Writes book.json. Run in this folder."""
import json
parts = [x["part"] for x in json.load(open("source_clean.json", encoding="utf-8"))]
en = ["Liss", "The Unfulfilled", "The Girl on the Suitcases", "Cards at Sters’s", "The Ship", "Doctor Philatre", "Armator and Cargo", "Brown",
      "Captain Guez", "At Table", "The Open Sea", "The Portrait and the Violin", "Butler", "Dagon", "The Invitation", "The Scandal", "Frezi Grant",
      "The Diver", "Daisy", "The Legend", "Gel-Gyu", "The Marble Figure", "The Yellow Dress", "Syncrite", "The Sail and Steam", "The Unknown Lady",
      "Peggy’s Evidence", "Butler’s Confession", "Cook", "Daisy’s Farewell", "At Biche’s", "On Board Again", "The Monument", "Goodbye, Biche",
      "The Shop Window", "Epilogue"]
ru = ["Лисс", "Несбывшееся", "Девушка на чемоданах", "Игра у Стерса", "Корабль", "Доктор Филатр", "«Арматор и груз»", "Браун", "Капитан Гез",
      "За столом", "В открытом море", "Портрет и скрипка", "Бутлер", "Дагон", "Приглашение", "Скандал", "Фрези Грант", "«Нырок»", "Дэзи", "Легенда",
      "Гель-Гью", "Мраморная фигура", "Желтое платье", "Синкрайт", "«Парус и Пар»", "Неизвестная", "Показания Пегги", "Признание Бутлера", "Кук",
      "Прощание с Дэзи", "У Биче", "Снова на палубе", "Памятник", "Прощание с Биче", "Витрина", "Эпилог"]
assert len(parts) == len(en) == len(ru) == 36
pics = [("I", "01_harbour", "Evening in the port of Liss: a young man on the pier looks at the cranes, the old houses and a ship under sail"),
        ("III", "02_suitcases", "On the quay beside a steamer a girl in a white hat and a blue skirt sits on her suitcases while agents crowd round her"),
        ("IV", "03_cards", "Three men playing cards by lamplight at a green table"),
        ("V", "04_stern", "At night a man on the quay leans towards the gilt lettering on the stern of a sailing ship"),
        ("XII", "05_violin", "In the captain’s cabin a man in white plays the violin while his passenger listens"),
        ("XVII", "06_frezi", "A girl in an ivory lace dress runs over the moonlit sea, away from a man in a boat; a sailing ship recedes"),
        ("XVIII", "07_diver", "Morning on the deck of a small schooner: a girl coils a rope and the rescued passenger stands by the rail"),
        ("XXI", "08_gelgyu", "The town of Gel-Gyu seen from the water on the night of the carnival, with fireworks, lanterns and boats"),
        ("XXII", "09_statue", "A marble girl with outstretched arms on a tall pedestal above the carnival crowd"),
        ("XXVI", "10_stair", "A young woman on the outside stair of a white hotel, people looking up at her from the yard"),
        ("XXXII", "11_deck", "By lantern light a young woman and two men on the deck of the ship, the lights of the town behind"),
        ("XXXV", "12_caravel", "A shop window with a model caravel; behind the man looking at it a girl covers his eyes, a big dog beside them"),
        ("E", "13_house", "A small house with verandas in a flowering garden by the sea; a girl in a yellow dress and her husband in front of it")]
focus = {"01_harbour": [[.2, .8], [.76, .6], [.5, .6]], "02_suitcases": [[.62, .66], [.25, .3], [.85, .65]], "03_cards": [[.5, .65], [.78, .3], [.28, .6]],
         "04_stern": [[.3, .6], [.76, .6], [.8, .2]], "05_violin": [[.56, .4], [.85, .75], [.35, .65]], "06_frezi": [[.66, .55], [.26, .75], [.15, .4]],
         "07_diver": [[.74, .65], [.19, .65], [.5, .35]], "08_gelgyu": [[.5, .55], [.25, .2], [.78, .7]], "09_statue": [[.5, .3], [.15, .75], [.8, .75]],
         "10_stair": [[.57, .4], [.15, .75], [.74, .75]], "11_deck": [[.45, .7], [.68, .65], [.75, .45]], "12_caravel": [[.52, .5], [.12, .6], [.86, .8]],
         "13_house": [[.5, .55], [.63, .75], [.38, .75]]}
B = {
 "slug": "she-who-runs-on-the-waves", "prefix": "She_Who_Runs_on_the_Waves", "lang": "en",
 "title": "She Who Runs on the Waves", "author": "Alexander Grin", "author_ru": "Александр Грин", "year": 1928,
 "title_original": "Бегущая по волнам",
 "publication_note": "first separate edition: Zemlya i Fabrika, Moscow and Leningrad, 1928",
 "source_note": "English translation made with AI (Claude) for this edition from the Russian text in the Collected Works in six volumes, vol. 5 (Moscow: Pravda, 1980), complete, paragraph for paragraph. The author numbered the chapters but did not name them; the names are given for this edition.",
 "translated_from": "the Russian original; translation made with AI (Claude) for this edition",
 "parts": parts, "names": dict(zip(parts, en)),
 "art": {p: a for p, a, _ in pics}, "art_alt": {a: d for _, a, d in pics}, "focus": focus,
 "toc_num_mm": 17,
 "glossary": [
  ["the Unfulfilled", "in the Russian, Nesbyvsheyesya: what has not come true, and may yet."],
  ["Liss, Gel-Gyu, Dagon", "ports of Grin’s invented sea country, like San Riol, Zurbagan and Cassette."],
  ["Frezi Grant", "the heroine of a sea legend made up by the author."],
  ["Armator", "a shipowner, one who fits out ships."],
  ["skipper, mate", "the master of a small vessel; the officer next below the captain."],
  ["Mary Celeste", "a real ship, found in the Atlantic in 1872 sailing without her crew."],
  ["Watteau, Callot", "French artists: painter of elegant festivals (1684–1721); engraver of fantastic scenes (1592–1635)."],
  ["Fragonard, Beardsley", "a French painter (1732–1806) and an English illustrator (1872–1898)."],
  ["cable", "a sea measure of about 185 metres."]],
 "thumb_art": "06_frezi", "thumb_position": "center", "cover_bg": ["#171c3a", "#141022"],
 "summary": "Recovering from a fever in the port of Liss, Thomas Harvey hears a voice say “she who runs on the waves”, and next day sees those words on the stern of a ship. He takes passage in her, and his voyage leads to a night alone in a boat, a town in carnival and two young women.",
 "site_description": "Thomas Harvey, stranded in the port of Liss after an illness, hears during a game of cards a voice that says “she who runs on the waves”. Next morning he finds a ship of that name and talks her ill-tempered captain into taking him aboard. Put into a boat in the open sea, he meets Frezi Grant, the girl of a sailors’ legend, and goes on to the carnival at Gel-Gyu, where her statue stands. Alexander Grin’s novel of 1928, complete, in a new English translation made with AI (Claude) for this edition.",
 "tags": ["Alexander Grin", "She Who Runs on the Waves", "Russian literature", "classic literature", "sea story", "novel", "public domain"],
 "hashtags": "#SheWhoRunsOnTheWaves #AlexanderGrin #russianliterature #publicdomain",
 "ru": {
  "title": "Бегущая по волнам", "author": "Александр Грин", "names": dict(zip(parts, ru)),
  "note": "Роман. Издание для чтения с оригинальными иллюстрациями.",
  "source_note": "Текст по изданию: А. С. Грин. Собрание сочинений в шести томах. Т. 5. — М.: Правда, 1980. Исправлены явные опечатки электронной копии. Главы у автора не озаглавлены: названия даны для этого издания.",
  "contents": "Содержание", "back": "О тексте",
  "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Томас Гарвей после болезни застревает в порту Лисс и во время игры в карты слышит голос: «Бегущая по волнам». Наутро он видит корабль с этим названием и уговаривает мрачного капитана взять его пассажиром. Высаженный в шлюпку в открытом море, он встречает Фрези Грант из морской легенды, а затем попадает на карнавал в Гель-Гью, где стоит ее статуя. Роман Александра Грина (1928), полный текст.",
  "thumb_sub": "Роман · 1928",
  "hashtags": "#БегущаяПоВолнам #АлександрГрин #русскаяклассика #общественноедостояние",
  "tags": ["Грин", "Александр Грин", "Бегущая по волнам", "русская классика", "роман"]}
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json written")

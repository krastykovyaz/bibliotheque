#!/usr/bin/env python3
"""Writes book.json."""
import json, os
parts = ["•", "I", "II", "III", "IV", "V", "VI"]
art = dict(zip(parts, ["1_bridge", "2_house", "3_dream", "4_workshop", "5_palace", "6_sleigh", "7_carriage"]))
B = {
 "slug": "what-is-to-be-done", "prefix": "What_Is_To_Be_Done", "lang": "en",
 "title": "What Is to Be Done?", "author": "Nikolai Chernyshevsky", "author_ru": "Николай Чернышевский", "year": 1863,
 "title_original": "Что делать?", "publication_note": "written in the Peter and Paul Fortress; first published in «Современник», 1863",
 "source_note": "English translation by N. H. Dole and S. S. Skidelsky (1886; text from Standard Ebooks). It drops or condenses some passages, mostly of physical intimacy (about 1,500 words of the Russian), and says that one scene with Kirsanov was altered. For this edition the passages found missing were newly translated from the Russian, and a few softened or mistaken sentences corrected. Russian text: ru.wikisource.org.",
 "parts": parts,
 "names": {"•": "A Vital Question", "I": "In Her Parents’ Family", "II": "First Love and Legal Marriage", "III": "Marriage and Second Love",
           "IV": "Second Marriage", "V": "New People and the Finale", "VI": "Change of Scenes"},
 "art": art,
 "art_alt": {"1_bridge": "The Liteiny bridge over the Neva on a summer night, a cap left on the rail",
             "2_house": "A tall house on Gorokhovaya Street, a young woman sewing at a lit window",
             "3_dream": "A woman steps from a dark cellar into a sunlit field",
             "4_workshop": "Four women at work round a long table with a sewing machine",
             "5_palace": "A palace of iron and glass among cornfields and orange trees",
             "6_sleigh": "A sleighing party with three horses in the snow",
             "7_carriage": "A lady in a pink dress and pink hat, with a bouquet, in an open carriage"},
 "glossary": [
   ["sapient reader", "the translators’ name for the “shrewd” reader (<i>проницательный читатель</i>) whom the author keeps teasing."],
   ["mílenki", "“my dear one”, Vera Pavlovna’s name for her husband."],
   ["khozyáïka, khozyáïn", "landlady or mistress of the house; landlord."],
   ["bátiushka, mátushka", "father, mother; also a familiar way of addressing people."],
   ["nu", "an exclamation: “well”, “come now”."],
   ["izvoshchik", "a cab driver, or his cab."],
   ["dacha", "a summer house in the country."],
   ["verst", "about 1.07 kilometres (two thirds of a mile)."],
   ["ruble, kopek", "Russian money; a ruble is a hundred kopeks."]],
 "thumb_art": "5_palace",
 "cover_bg": ["#181d39", "#2b1d29"],
 "summary": "Vera Pavlovna escapes a marriage her mother has arranged, founds a sewing workshop run by the women themselves, and looks for a way of living in which love and freedom do not destroy each other. The novel Chernyshevsky wrote in prison, which a generation of Russian readers took as a programme.",
 "site_description": "Young Vera Pavlovna escapes from her mother’s plans for her through a marriage with a medical student, starts a sewing workshop that the women run themselves, falls in love with her husband’s closest friend, and dreams four dreams about what life could be. Chernyshevsky wrote the novel in the Peter and Paul Fortress in 1862-63, and it became one of the most influential books in Russia.",
 "tags": ["Chernyshevsky", "Nikolai Chernyshevsky", "What Is to Be Done", "Russian literature", "classic literature", "public domain"],
 "hashtags": "#Chernyshevsky #classicliterature #Russianliterature #publicdomain",
 "translated_from": "the Russian original",
 "toc_num_mm": 12,
 "ru": {
  "title": "Что делать?", "author": "Николай Чернышевский",
  "names": {"•": "Из рассказов о новых людях", "I": "В родительском семействе", "II": "Первая любовь и законный брак", "III": "Замужество и вторая любовь",
            "IV": "Второе замужество", "V": "Новые лица и развязка", "VI": "Перемена декораций"},
  "note": "Роман напечатан в журнале «Современник» в 1863 году. Издание для чтения с оригинальными иллюстрациями.",
  "source_note": "Текст с ru.wikisource.org (по изданию: Н. Г. Чернышевский, «Что делать?», Л.: Наука, 1975); три пропущенных там места восполнены по другой редакции того же сайта.",
  "contents": "Содержание", "back": "О тексте",
  "small": "Текст романа находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Вера Павловна уходит от замужества, которое готовит ей мать, открывает швейную мастерскую, где хозяйками становятся сами работницы, и ищет жизнь, в которой любовь и свобода не губят друг друга. Роман, написанный Чернышевским в Петропавловской крепости.",
  "thumb_sub": "РОМАН", "hashtags": "#Чернышевский #русскаяклассика #роман #общественноедостояние",
  "tags": ["Чернышевский", "Что делать", "роман", "русская классика"]
 }
}
json.dump(B, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "book.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

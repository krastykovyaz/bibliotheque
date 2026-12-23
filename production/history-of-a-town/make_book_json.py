#!/usr/bin/env python3
"""Writes book.json (reading edition only: no voices, no video). Pictures come from art_meta_[abc].json."""
import json

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV"]
EN = ["From the Editor", "The Archivist to the Reader", "On the Origin of the Glupovites", "A List of the Town Governors", "The Music Box",
      "The Six Lady Governors", "An Account of Dvoekurov", "The Hungry Town", "The Straw Town", "The Fantastic Traveller", "Wars for Enlightenment",
      "Release from Wars", "Mammon Worship and Repentance", "Repentance Confirmed. Conclusion", "Documents in Evidence"]
RU = ["От издателя", "Обращение к читателю", "О корени происхождения глуповцев", "Опись градоначальникам", "Органчик",
      "Сказание о шести градоначальницах", "Известие о Двоекурове", "Голодный город", "Соломенный город", "Фантастический путешественник",
      "Войны за просвещение", "Эпоха увольнения от войн", "Поклонение мамоне и покаяние", "Подтверждение покаяния. Заключение", "Оправдательные документы"]

src = {d["part"]: d["paragraphs"] for d in json.load(open("source_clean.json", encoding="utf-8"))}
pics = [p for x in "abc" for p in json.load(open(f"art_meta_{x}.json", encoding="utf-8"))]
art = {p["part"]: p["name"] for p in pics if not p["figure"]}
# the picture makers count every paragraph of the part; build_pdf does not count "§ " subheadings
figures = [{"part": p["part"], "after": sum(not t.startswith("§ ") for t in src[p["part"]][:p["para"]]), "art": p["name"],
            "caption": p["caption"], "caption_ru": p["caption_ru"]} for p in pics if p["figure"]]
assert list(sorted(art, key=K.index)) == K, sorted(art)

SRC_EN = ("Russian text from ru.wikisource.org, as transcribed from az.lib.ru after the Collected Works in twenty volumes, vol. 8 (Moscow, 1969). "
          "The words are those of that transcription, apart from a few evident misprints set right and lost stress marks restored; the academic edition's notes "
          "and the variant drafts are left out, the author's own footnotes are kept. The English translation is complete and was made for this edition from the Russian by an AI (Claude).")
SRC_RU = ("Текст из русской Викитеки (по публикации az.lib.ru: Собрание сочинений в двадцати томах, т. 8, Москва, 1969). "
          "Слова сохранены по этой расшифровке; исправлены лишь явные опечатки и восстановлены утраченные знаки ударения; примечания академического издания "
          "и другие редакции опущены, авторские сноски сохранены. Английский перевод полный и сделан для этого издания искусственным интеллектом (Claude).")

B = {
    "slug": "history-of-a-town", "prefix": "History_of_a_Town", "lang": "en",
    "title": "The History of a Town", "author": "Mikhail Saltykov-Shchedrin", "author_ru": "Михаил Салтыков-Щедрин",
    "year": 1870, "title_original": "История одного города", "publication_note": "first published in 1869 and 1870",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "text_note": "Our own complete translation, made by an AI (Claude).",
    "parts": K, "names": dict(zip(K, EN)), "toc_num_mm": 14,
    "art": art, "figures": figures, "art_alt": {p["name"]: p["alt"] for p in pics},
    "glossary": [
        ["Glupov", "the name of the town, from the Russian glupy, stupid; its people are the Glupovites."],
        ["town governor", "the gradonachalnik, the official set by the government over a town."],
        ["brigadier", "a rank between colonel and general."],
        ["streltsy, gunners", "old musketeers and artillerymen; here, quarters of the town named after them."],
        ["Biron, Potemkin, Razumovsky", "favourites of the empresses of the 18th century."],
        ["Kostomarov, Solovyov, Pogodin", "Russian historians of Shchedrin's time."],
        ["tax farmer", "a man who bought the right to sell vodka and collect the duty on it."],
        ["arrears", "taxes not yet paid, often exacted by flogging."],
        ["sazhen, arshin, vershok", "old measures: about 2.1 m, 71 cm and 4.4 cm."],
        ["Yarilo, Volos, Perun", "gods of the pagan Slavs."],
        ["— Ed.", "footnotes signed so are Shchedrin's own, written as the editor of the chronicle."],
    ],
    "cover_bg": ["#2a1e2e", "#2a1e2e"],
    "summary": "The chronicle of the town of Glupov and its governors, from a governor with a music box in his head to the grim Ugryum-Burcheyev who sets out to stop a river.",
    "site_description": "Saltykov-Shchedrin's satirical novel of 1869-1870: an archivist's chronicle of the town of Glupov and the governors who ruled it from 1731 to 1825. A governor with a music box in his head, six rival lady governors, wars for enlightenment, and Ugryum-Burcheyev, who turns the town into barracks and tries to stop a river. Complete English translation made by an AI (Claude). Illustrated PDF.",
    "tags": ["Saltykov-Shchedrin", "The History of a Town", "satire", "Russian literature", "classic literature", "public domain"],
    "hashtags": "#SaltykovShchedrin #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "История одного города", "author": "Михаил Салтыков-Щедрин", "names": dict(zip(K, RU)),
        "note": "Роман М. Е. Салтыкова-Щедрина. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Сатирический роман Салтыкова-Щедрина 1869—1870 годов: летопись города Глупова и его градоначальников с 1731 по 1825 год. Градоначальник с органчиком в голове, шесть градоначальниц, войны за просвещение и Угрюм-Бурчеев, решивший унять реку.",
        "hashtags": "#СалтыковЩедрин #историяодногогорода #русскаяклассика #общественноедостояние",
        "tags": ["Салтыков-Щедрин", "История одного города", "сатира", "русская классика"],
    },
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(pics), "pictures,", len(figures), "figures")

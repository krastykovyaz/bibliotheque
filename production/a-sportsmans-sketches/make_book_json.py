#!/usr/bin/env python3
"""Writes book.json from art_meta_*.json (pictures) and the story lists. Site package only: no voice scripts, scenes or episodes."""
import glob, json
src = json.load(open("source_clean.json", encoding="utf-8"))
K = [x["part"] for x in src]
EN = ["Hor and Kalinitch", "Yermolai and the Miller’s Wife", "Raspberry Spring", "The District Doctor", "My Neighbour Radilov", "The Peasant Proprietor Ovsyanikov", "Lgov", "Byezhin Prairie",
      "Kassyan of Fair Springs", "The Agent", "The Counting-House", "Biryuk", "Two Country Gentlemen", "Lebedyan", "Tatyana Borissovna and Her Nephew", "Death", "The Singers",
      "Piotr Petrovitch Karataev", "The Tryst", "The Hamlet of the Shtchigri District", "Tchertop-hanov and Nedopyuskin", "The End of Tchertop-hanov", "A Living Relic", "The Rattling of Wheels", "Epilogue: The Forest and the Steppe"]
RU = [x["title_ru"] for x in src]
items = [it for f in sorted(glob.glob("art_meta_*.json")) for it in json.load(open(f, encoding="utf-8"))]
names = [it["name"] for it in items]; assert len(names) == len(set(names))
ART, FIGS = {}, []
for it in items:
    if it.get("art_part"): ART[it["part"]] = it["name"]
for it in items:
    if not it.get("art_part"):
        FIGS.append({"part": it["part"], "after": max(1, it["para"] - 1), "art": it["name"], "caption": it["fig"]["caption"], "caption_ru": it["fig"]["caption_ru"]})
assert set(ART) == set(K), set(K) - set(ART)
used = set(ART.values()) | {f["art"] for f in FIGS}
ALT = {it["name"]: it["alt"][:170] for it in items if it["name"] in used}
FOCUS = {it["name"]: it["focus"] for it in items if it["name"] in used}
FX = {it["name"]: it["fx"] for it in items if it["name"] in used and it.get("fx")}
SRC_EN = ("Russian text from ru.wikisource.org (the stories as printed in Turgenev’s collected works), checked word by word against az.lib.ru; the two sources differ in scan errors only, and the better reading was taken in each case "
          "(66 corrections of obvious scan errors). The author’s own footnotes and the editors’ translations of foreign phrases are left out. "
          "English translation by Constance Garnett (Project Gutenberg ebooks #8597 and #8744), complete: all 25 stories of the 1880 collection; her words are unchanged apart from 135 corrections of typographical slips, "
          "and her paragraphing was adapted to the Russian. Where she has no English for a Russian passage the page is left blank.")
SRC_RU = ("Русский текст с ru.wikisource.org, сверен слово в слово с az.lib.ru; источники расходятся только в опечатках распознавания, в каждом случае выбрано верное чтение (66 исправлений явных ошибок). "
          "Авторские примечания и редакторские переводы иностранных фраз опущены. Английский перевод Констанс Гарнетт (Project Gutenberg, № 8597 и № 8744): все 25 рассказов издания 1880 года; "
          "абзацы английского текста приведены в соответствие с русским.")
G = [
    ["verst, sazhen, arshin, vershok", "Russian measures: a verst is about 1.07 km (two thirds of a mile), a sazhen 2.13 m (7 ft), an arshin 71 cm (28 in), a vershok 4.4 cm (1.75 in). Garnett often turns versts into miles; the numbers were not changed."],
    ["desyatina, pood, vedro", "a desyatina is about 1.1 hectares (2.7 acres), a pood about 16 kg (36 lb), a vedro a bucket of about 12 litres."],
    ["serf, barshchina, obrok", "a serf (krepostnoi) belonged to a landowner; he worked for the master (barshchina, labour service) or paid him a yearly rent (obrok, quit-rent). Serfdom was abolished in 1861."],
    ["barin, barynya", "master and mistress, the landowner and his wife, as the peasants address them."],
    ["starosta, burmister, steward (agent)", "the village elder; the burmister is the steward of a large estate (in Garnett, “the agent”)."],
    ["izba, kvass, kasha", "the peasant log cottage with its great stove; kvass is a mildly fermented rye-bread drink; kasha a porridge of buckwheat or millet."],
    ["tarantass, droshky, telega, troika", "the tarantass is a long, springless four-wheeled carriage; the droshky a light open carriage; the telega a peasant cart; a troika a team of three horses abreast."],
    ["Orel, Kaluga, Tula, Tambov", "the provinces of central Russia where the sketches are set: black earth and forest, ravines and rivers (the Oka, the Zusha, the Bezhin meadow near Tula)."],
    ["the Sportsman", "the unnamed narrator, a landowner with a gun, a dog and a hunting-guide (Yermolai), who walks, shoots and listens. The tales are told in the first person; he meets landowners, peasants, serfs and clerks."],
    ["hunting terms", "woodcock, snipe, partridge, grouse and black grouse are shot over a pointer or setter; the evening “flight” (tyaga) is the time when woodcock fly over the clearings; the borzoi are used for hare."],
]
B = {
    "slug": "a-sportsmans-sketches", "prefix": "A_Sportsmans_Sketches", "lang": "en",
    "title": "A Sportsman’s Sketches", "author": "Ivan Turgenev", "author_ru": "Иван Тургенев", "year": 1852, "title_original": "Записки охотника",
    "publication_note": "the first sketches appeared in «Современник» (The Contemporary) from 1847; the first book edition, 21 stories, in 1852; three more stories were added in 1872–1874 and the Epilogue «Лес и степь» in 1880; 25 stories",
    "source_note": SRC_EN, "translated_from": "the Russian original, in Constance Garnett’s English translation (1895)",
    "translation_credit": {"translator": "Constance Garnett", "year": 1895, "gutenberg_ids": [8597, 8744],
                           "edition": "A Sportsman’s Sketches, vols. 1 and 2 (Project Gutenberg ebooks #8597 and #8744; first printed London: Heinemann, 1895)",
                           "url": "https://www.gutenberg.org/ebooks/8597",
                           "status": "public domain (translator Constance Garnett, 1861–1946; her name is confirmed by the Project Gutenberg files and catalogue; the year 1895 is not stated in the files or in the catalogue and is given from general knowledge of her bibliography, not checked in this edition)"},
    "text_note": "Complete in Constance Garnett’s English (1895), aligned to the Russian original paragraph by paragraph. Where Garnett left out a passage the English page is blank; some names, numbers and words differ from the Russian.",
    "toc_num_mm": 17, "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": FIGS, "art_alt": ALT, "art_desc": ALT, "focus": FOCUS, "fx": FX, "glossary": G,
    "thumb_art": ART["VIII"], "thumb_position": "50% 55%", "thumb_sub": "TWENTY-FIVE STORIES", "cover_bg": ["#3a4a68", "#24301c"],
    "summary": "A gentleman with a gun and a dog walks the fields, woods and villages of central Russia and listens: to serfs and landowners, a boy on a night watch, a dying doctor’s patient, a singer in a tavern, a woman who lies in a shed. Turgenev’s book that helped to end serfdom, in twenty-five stories.",
    "site_description": "“Give me your hand, gentle reader, and come along with me.” A hunter walks and rides through the Orel, Tula and Kaluga country in the 1840s, with his gun, his dog and his guide Yermolai, and meets the Russia of the serf estates: Hor and Kalinitch, the practical peasant and the dreaming one; the boys by the night fire on the Bezhin meadow telling of the house-spirit and the drowned; the tavern singing contest of Yakov the Turk; Chertop-hanov, the violent squire and his horse; and Lukerya, the “living relic”, a paralysed girl who sings in her shed. Ivan Turgenev’s Sportsman’s Sketches (1847–1880) made the peasant a person on the page, and it is said to have moved Alexander II to free the serfs. All twenty-five stories, complete, in Constance Garnett’s English translation (1895), with the Russian original beside it and 58 illustrations.",
    "tags": ["Turgenev", "Ivan Turgenev", "A Sportsman's Sketches", "Hunter's Notes", "Constance Garnett", "Russian literature", "classic literature", "short stories", "public domain", "serfdom", "English translation"],
    "hashtags": "#Turgenev #classicliterature #russianliterature #publicdomain #shortstories",
    "ru": {
        "title": "Записки охотника", "author": "Иван Тургенев", "names": dict(zip(K, RU)),
        "note": "Двадцать пять рассказов, 1847–1880. Полный текст для чтения с иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "«Дайте мне руку, любезный читатель, и поедемте вместе со мной». Охотник с ружьём и собакой ездит и ходит по Орловским, Тульским и Калужским местам 1840-х годов и встречает Россию крепостной деревни: Хоря и Калиныча, мальчиков у ночного костра на Бежином лугу, певческое состязание Яшки-Турка, помещика Чертопханова и его коня, больную Лукерью — «живые мощи». Двадцать пять рассказов полностью; английский перевод Констанс Гарнетт (1895) рядом с русским текстом.",
        "thumb_sub": "ДВАДЦАТЬ ПЯТЬ РАССКАЗОВ", "hashtags": "#Тургенев #русскаяклассика #общественноедостояние #рассказы",
        "tags": ["Тургенев", "Иван Тургенев", "Записки охотника", "русская классика", "рассказы", "читать онлайн"],
    },
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(K), "parts,", len(ART), "openers,", len(FIGS), "figures,", len(used), "pictures")

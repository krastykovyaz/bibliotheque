#!/usr/bin/env python3
"""Writes book.json. Run in this folder."""
import json
PARTS = "I II III IV V VI VII VIII IX X".split()
EN = ["The Ruins", "Queer Characters", "My Father and I", "I Make Some New Acquaintances", "My Acquaintanceship Is Continued",
      "Among the “Grey Stones”", "Tiburtsi Appears on the Scene", "Autumn", "The Doll", "Conclusion"]
RU = ["Развалины", "Проблематические натуры", "Я и мой отец", "Я приобретаю новое знакомство", "Знакомство продолжается",
      "Среди «серых камней»", "На сцену является пан Тыбурций", "Осенью", "Кукла", "Заключение"]
ART = ["1_castle", "2_street", "3_garden", "4_window", "5_meadow", "6_crypt", "7_caught", "8_autumn", "9_doll", "10_grave"]


def fig(part, after, art, en, ru): return {"part": part, "after": after, "art": art, "caption": en, "caption_ru": ru}


B = {
 "slug": "in-bad-company", "prefix": "In_Bad_Company", "lang": "en", "title": "In Bad Company", "author": "Vladimir Korolenko",
 "author_ru": "Владимир Короленко", "year": 1885, "title_original": "В дурном обществе",
 "publication_note": "first published in the magazine «Русская мысль», 1885, No. 10; a shortened version for children appeared in 1886 as «Дети подземелья»",
 "source_note": "Russian text from ru.wikisource.org (after the Complete Works of 1914, in modern spelling), the full story, not the shortened «Дети подземелья»; the wiki footnotes are left out. English translation by Marian Fell from «Makar’s Dream and Other Stories» (1916), Project Gutenberg ebook #62555. It was compared with the Russian: one paragraph of Part II and most of one line of Part VII that are missing there were translated anew, one short cry was given in full, and two slips were corrected.",
 "translated_from": "the Russian original, in Marian Fell’s English translation",
 "translation_credit": {"translator": "Marian Fell", "gutenberg_id": 62555, "url": "https://www.gutenberg.org/ebooks/62555", "status": "public domain in the United States (published 1916)"},
 "parts": PARTS, "names": dict(zip(PARTS, EN)), "art": dict(zip(PARTS, ART)),
 "figures": [
  fig("II", 30, "2_barrel", "Tiburtsi on his barrel", "Пан Тыбурций на бочке"),
  fig("III", 6, "3_mill", "The town wakes by the mill", "Утро у мельницы"),
  fig("IV", 49, "4_chapel", "A meeting in the chapel", "Встреча в часовне"),
  fig("VII", 54, "7_supper", "Supper in the vault", "Обед в подземелье"),
  fig("IX", 40, "9_study", "“Here is your doll”", "«Вот твоя кукла, малый!..»"),
 ],
 "art_alt": {
  "1_castle": "At dusk a boy looks across a pond at the ruined castle among its poplars, the old chapel on the hill beyond",
  "2_street": "The old Professor, stooped under his great cap, in a street of the little town among idlers who tease him",
  "2_barrel": "Tiburtsi in his rags declaims from a barrel to peasants in straw hats on the market square",
  "3_garden": "In the evening garden the father sits bowed on a bench while his son watches from behind the shrubs",
  "3_mill": "A boy walks by the mill pond at sunrise as the great wheel begins to turn",
  "4_window": "One boy climbs on another’s back to look through the window of the old chapel among leaning crosses",
  "4_chapel": "In the chapel Vasya and Valek face one another; little Marusia stands by the altar and an owl flies overhead",
  "5_meadow": "Valek lies in the grass while Marusia and Vasya sit among flowers and grey stones below the chapel",
  "6_crypt": "Light falls into the vault under the chapel: the Professor sews, Marusia sits on the floor, Valek and Vasya come with apples",
  "7_caught": "Tiburtsi holds Vasya upside down by one leg while Valek and Marusia look on",
  "7_supper": "The company eats by the fire in the vault, Marusia on Tiburtsi’s knee",
  "8_autumn": "Marusia sits in the autumn sun between Valek and Vasya while yellow birch leaves fall",
  "9_doll": "Marusia lies on her bed in the vault holding the big doll, Vasya beside her",
  "9_study": "In the father’s study Tiburtsi holds out the doll; the judge lays his hand on his son’s head",
  "10_grave": "A grown brother and sister sit under the birches by a small fenced grave covered with flowers",
 },
 "glossary": [
  ["pan", "the Polish and Ukrainian word for a gentleman, “Mr.” or “sir”."],
  ["Uniate chapel", "Fell’s “dissenting chapel”: a chapel of the Uniates, Christians of the eastern rite joined to the Church of Rome."],
  ["haiduks", "armed servants of a Polish magnate."],
  ["Karmeliuk", "Ustim Karmeliuk (1787–1835), a Ukrainian peasant who led risings in Podolia."],
  ["Patres conscripti", "Latin, “Conscript Fathers”, the form of address to the Roman Senate."],
  ["gorelka", "vodka distilled from grain."],
  ["witch-ball", "a tangle of twisted stalks in a field, which peasants took for sorcery."],
  ["proboszcz", "Polish for a parish priest."],
  ["sub conditionem", "Latin, “on condition”."],
  ["amice", "Latin, “friend”."],
  ["suum cuique", "Latin, “to each his own”."],
  ["curriculum vitae", "Latin, “the course of a life”."],
  ["Domine", "Latin, “master”, “sir”."],
 ],
 "thumb_art": "9_doll", "thumb_position": "50% 50%", "thumb_sub": "A STORY", "cover_bg": ["#28304e", "#3a3a2c"],
 "summary": "A judge’s lonely son finds friends among the homeless people who live under a ruined chapel, and a little girl who is slowly dying there.",
 "site_description": "Since his mother’s death Vasya, the son of the town judge, has grown up by himself. On the hill among old graves he meets Valek and little Marusia, children of the “bad company” that has found shelter in a vault under a ruined chapel. Korolenko’s story of 1885 in full (the school version is known as “Children of the Underground”), in Marian Fell’s translation, with the Russian text and new illustrations.",
 "tags": ["Korolenko", "Vladimir Korolenko", "In Bad Company", "Children of the Underground", "Russian literature", "classic literature", "public domain"],
 "hashtags": "#Korolenko #classicliterature #russianliterature #publicdomain",
 "ru": {
  "title": "В дурном обществе", "author": "Владимир Короленко", "names": dict(zip(PARTS, RU)),
  "note": "Повесть 1885 года, полный текст (сокращённая версия для детей известна как «Дети подземелья»). Издание для чтения с оригинальными иллюстрациями.",
  "source_note": "Текст из русской Викитеки (Полное собрание сочинений 1914 г., современная орфография). Примечания Викитеки опущены. С печатным изданием не сверялся.",
  "contents": "Содержание", "back": "О тексте",
  "description": "После смерти матери Вася, сын городского судьи, растёт сам по себе. На горе среди старых могил он знакомится с Валеком и маленькой Марусей — детьми из «дурного общества», нашедшего приют в подземелье заброшенной часовни. Повесть Короленко 1885 года полностью, с новыми иллюстрациями.",
  "publication_note": "Впервые напечатано в журнале «Русская мысль», 1885, № 10", "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА", "hashtags": "#Короленко #аудиокнига #русскаяклассика",
  "tags": ["Короленко", "Владимир Короленко", "В дурном обществе", "Дети подземелья", "аудиокнига", "школьная программа", "русская литература"],
 },
 "music": "calm",
}
T = json.load(open("translation_en.json", encoding="utf-8"))
assert all(0 < f["after"] <= len(T[f["part"]]) and f["art"] in B["art_alt"] for f in B["figures"]) and all(a in B["art_alt"] for a in ART)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

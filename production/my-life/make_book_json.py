#!/usr/bin/env python3
"""Writes book.json (no video scenes yet: the voicing comes later). Pictures come from make_art.py."""
import json
from make_art import NAMES
K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]
EN = ["The Ninth Dismissal", "Rehearsal at the Azhoguins’", "The Railway and Cheprakov", "The Engineer at Dubechnia", "Little Profit", "Doctor Blagovo’s Visit", "Maria Victorovna",
      "The Governor’s Summons", "The Green Parrot", "The Mill at Dubechnia", "Bad Roads", "The Peasants and the Carts", "By the Millpond", "Under the Apple Trees", "The School at Kurilovka",
      "A Cry in the Night", "Cleopatra on the Stage", "The Flight", "Masha’s Letter", "Nothing Passes"]
RU = ["Девятая должность", "Репетиция у Ажогиных", "Железная дорога и Чепраков", "Инженер в Дубечне", "Маленькая польза", "Доктор Благово", "Мария Викторовна", "Вызов к губернатору",
      "Зелёный попугай", "Мельница в Дубечне", "Распутица", "Мужики и подводы", "У мельничной запруды", "Под яблонями", "Школа в Куриловке", "Крик в ночи", "Клеопатра на сцене",
      "Бегство", "Письмо Маши", "Ничто не проходит"]
ART_FILES = list(NAMES)
ALT = {
 "01_dismissed": "A drawing-room on a rainy day: an old man in a long dark coat with a furled umbrella, holding forth to his young son in a grey blouse, who stands by the window",
 "02_rehearsal": "Behind the stage of an amateur play: a thin painter and a young man in a grey blouse working at a big painted backdrop of green hills and a sun, a ladder beside it",
 "03_railway": "A railway embankment in the country with rails, a station building and a group of bearded labourers and a young man talking",
 "04_the_engineer": "A stout bearded engineer with a watch chain, the thin painter and the young man in the field before a station house, a cart and horse behind them",
 "05_little_profit": "A young painter on a long ladder at a white church with a green roof while townspeople in the street below look on and jeer",
 "06_doctor_blagovo": "A plain room on a rainy day: a young doctor in a white tunic sits on a chair by a bed, the young workman stands by a table with two teacups and a lamp",
 "07_cemetery_church": "Inside a cemetery church two painters at the golden iconostasis they are gilding, candles burning and a ladder by the wall",
 "08_slaughterhouse": "Early morning at the slaughterhouse: a red-haired butcher in a bloodied apron with an axe, the young man beside him and a sledge loaded with meat",
 "09_green_parrot": "A dark-haired lady in a rose dress and the young man in a drawing-room, a green parrot on a perch between them, a bookcase and a window on a garden",
 "10_the_mill": "A watermill beside a pond in spring: a big water-wheel, a young woman in a white dress and a young man in a grey blouse on the bank",
 "11_rain_at_the_estate": "Rain over a country manor house: a stout bearded engineer and another man in wet coats talk in front of the house between two trees",
 "12_peasants_and_carts": "A farmyard with a loaded cart and a group of bearded peasants shouting and gesturing, a lady in a rose dress standing on the right before a house",
 "13_by_the_mill": "At sunset by the pond a bearded man sits on the bank, a small dog beside him, while a young woman in white and a young man listen",
 "14_under_the_apple_trees": "In an orchard of blossoming apple trees at dusk a fair-haired young woman and a doctor in a white tunic meet while a young man watches from far away",
 "15_the_school": "A new village school with a bright green roof and a flag, children in front, a young couple and two peasants with an icon at the opening ceremony",
 "16_night_cry": "A dark house at night in rain and moonlight with one lit window; a young woman in a pale nightdress and a young man with a candle stand outside",
 "17_cleopatra_on_stage": "On a small stage with red curtains and a painted backdrop a young woman in a golden dress stands beside three thin ladies in dark dresses",
 "18_the_flight": "A rainy lamplit street at night: a young man hurries a fair-haired young woman along, sheltering her under the skirt of his coat",
 "19_the_letter": "A poor room by lamplight: a fair-haired young woman sits reading a letter by a sick painter’s bed while her brother stands beside her",
 "20_nothing_passes": "A summer path by a cemetery: a young man and a lady in blue walk side by side with a little girl in a red dress between crosses and trees",
}
GLOSS = [
 ["verst", "a Russian measure of distance, a little more than a kilometre (two thirds of a mile)."],
 ["rouble, copeck", "a rouble is a hundred copecks; Misail’s day wage is twenty copecks, a few pence."],
 ["architect of the town, nobleman", "Misail’s father is the town architect, proud of a rank and of his “nobility”; a nobleman was not expected to do manual labour, which is why Misail’s trade shocks the town."],
 ["Great Gentry Street", "Bolshaya Dvoryanskaya, the main street of the provincial town, where the Poloznievs, the engineer and the Azhoguins live."],
 ["tableaux vivants", "a fashionable amusement: living pictures, in which people stand still in costume to show a famous painting or a scene."],
 ["Little Profit", "Misail’s nickname, “Malenkaya Polza” in the Russian: the townspeople jeer at him, a gentleman who works, as a man of small use."],
 ["Lent", "the forty days before Easter, when meat and dairy foods are not eaten; the book’s year turns on Lent, Easter, the Christmas fast."],
 ["house-painter, gilder", "Misail’s trade: he paints roofs, walls and scenery and gilds church fittings, working with Radish, an older master."],
 ["Dubechnia and Kurilovka", "the first railway station on the new line, with the estate and the mill, and the peasant village three miles from it, where the school is built."],
 ["the “railies”", "the translators’ word for the crowds of ragamuffins the new railway brought to the town (in Russian, “chugunka”, “the iron road”)."],
 ["the marshal of the nobility, the governor", "the nobles of a province elected a marshal; the governor was the tsar’s official in charge of the province. Misail’s father asks both to bring him to order."],
 ["Te Deum", "a solemn thanksgiving service, sung at the opening of the school."],
 ["ikon", "the translators’ spelling of icon, a holy picture; peasants gave a blessed icon to a new school."],
 ["Cleopatra of Egypt", "the heroine of a part in a play, and the name of Misail’s sister Cleopatra, whom their father named in the grand style of old Russia."],
 ["the “mysterious Cross”", "in the Russian, the “mysterious X”: Dr Blagovo’s name for the unknown future happiness of mankind, which, he says, awaits us in the remote future."],
]
B = {
  "slug": "my-life", "prefix": "My_Life", "lang": "en", "title": "My Life", "subtitle": "The Story of a Provincial",
  "author": "Anton Chekhov", "author_ru": "Антон Чехов", "year": 1896, "title_original": "Моя жизнь (Рассказ провинциала)",
  "publication_note": "first published in Niva’s monthly literary supplements, October to December 1896, as “a story by Anton Chekhov”, subtitled “The Story of a Provincial”",
  "source_note": ("Russian text from ru.wikisource.org («Моя жизнь», the text of the Complete Works of Chekhov, vol. 9, as given by the Fundamental Electronic Library), compared with the az.lib.ru text; only markup, stress marks and seven obvious scan errors were corrected. "
                  "English translation by S. S. Koteliansky and Gilbert Cannan, from “My Life and Other Stories” (London: C. W. Daniel, 1920; New York: Charles Scribner’s Sons), taken from the OCR text on Wikisource and the Internet Archive, "
                  "with the scanning errors corrected and nothing else changed. The twenty chapters are numbered as in the original; their titles were added for this edition."),
  "translated_from": "the Russian original (existing English translation by S. S. Koteliansky and Gilbert Cannan, 1920)",
  "translation_credit": {"translators": ["S. S. Koteliansky", "Gilbert Cannan"], "year": 1920, "work": "My Life and Other Stories (“My Life” is the first story)",
     "publisher": "C. W. Daniel, London; Charles Scribner’s Sons, New York",
     "source": "en.wikisource.org, “My Life and other Stories/My Life”; Internet Archive scans mylifeandotherst00chekuoft and mylifeotherstori00chekuoft (checked against each other)",
     "status": "public domain: published in the United States in 1920 (before 1929); both translators died in 1955",
     "differences": "alignment.json: three Russian paragraphs were cut in two by the translators and are joined here; one short Russian paragraph (XIX, the doctor’s joke about hell) is not in the 1920 translation and is left empty; there are a few small differences of number and wording, see the report"},
  "text_note": "The English text is the 1920 translation by S. S. Koteliansky and Gilbert Cannan (public domain). Scanning errors were corrected; one short sentence of the original that the translators left out is not supplied.",
  "parts": K, "names": dict(zip(K, EN)), "art": dict(zip(K, ART_FILES)), "art_alt": ALT, "glossary": GLOSS,
  "thumb_art": "10_the_mill", "thumb_position": "50% 60%", "thumb_sub": "A NOVELLA<br>AUDIOBOOK", "cover_bg": ["#1a1c2c", "#2a3a2c"],
  "summary": "The son of a proud provincial architect refuses a clerk’s career and becomes a house-painter, to the horror of his father and the whole town. Chekhov’s long story of 1896 follows Misail Poloznev through love, a doomed marriage to an engineer’s clever daughter, a village school and the peasants he tries to understand.",
  "site_description": ("Misail Poloznev, the son of the town architect, has been dismissed from his ninth post. He tells his father that he will work with his hands, and so begins the life that gives the story its title: he becomes a house-painter, is called “Little Profit” by the townspeople, and is cut by every respectable acquaintance except his sister Cleopatra and Dr Blagovo. "
                       "He falls in love with Maria Victorovna, the engineer’s daughter, who loves the idea of simple labour; they marry and go to live in a mill among the peasants, and the marriage and the experiment slowly come apart. "
                       "Chekhov’s “Story of a Provincial” (1896) is his longest story about a man who tries to live by a principle, and about the gap between ideas and people. Translated by S. S. Koteliansky and Gilbert Cannan (1920); complete, in 20 chapters."),
  "tags": ["Chekhov", "Anton Chekhov", "My Life", "The Story of a Provincial", "audiobook", "Russian literature", "classic literature", "novella", "public domain", "English audiobook"],
  "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #publicdomain",
  "episodes": [
    {"title": "The Ninth Dismissal", "from_part": "I", "to_part": "IV", "thumb_art": "01_dismissed",
     "blurb": "Misail loses his ninth post and tells his father he will work with his hands. Theatricals at the Azhoguins’, a railway clerk’s job at Dubechnia and the engineer Dolzhikov.",
     "title_ru": "Девятая должность", "blurb_ru": "Мисаил теряет девятую должность и говорит отцу, что будет трудиться руками. Спектакли у Ажогиных, служба на железной дороге в Дубечне и инженер Должиков."},
    {"title": "Little Profit", "from_part": "V", "to_part": "VIII", "thumb_art": "05_little_profit",
     "blurb": "The house-painter’s life: the jeers of the street, Doctor Blagovo’s arguments about progress and labour, the cemetery church, Maria Victorovna, and the governor’s summons.",
     "title_ru": "Маленькая польза", "blurb_ru": "Жизнь маляра: насмешки улицы, споры с доктором Благово о прогрессе и труде, кладбищенская церковь, Мария Викторовна и вызов к губернатору."},
    {"title": "The Mill at Dubechnia", "from_part": "IX", "to_part": "XII", "thumb_art": "10_the_mill",
     "blurb": "The engineer’s daughter and the painter fall in love and marry; they settle at the mill, where the rain, the bailiff and the peasants of Kurilovka test their life together.",
     "title_ru": "Мельница в Дубечне", "blurb_ru": "Дочь инженера и маляр влюбляются и женятся; они поселяются на мельнице, где дождь, управляющий и куриловские мужики испытывают их жизнь."},
    {"title": "Under the Apple Trees", "from_part": "XIII", "to_part": "XVI", "thumb_art": "14_under_the_apple_trees",
     "blurb": "Stiepan’s stories by the millpond, Cleopatra’s secret, the school at Kurilovka, and the night cry that ends Masha’s life in the country.",
     "title_ru": "Под яблонями", "blurb_ru": "Рассказы Степана у запруды, тайна Клеопатры, школа в Куриловке и ночной крик, после которого Маша уезжает из деревни."},
    {"title": "Nothing Passes", "from_part": "XVII", "to_part": "XX", "thumb_art": "20_nothing_passes",
     "blurb": "Cleopatra on the stage, the flight through the night streets, Masha’s letter from afar and a quiet ending among the graves.",
     "title_ru": "Ничто не проходит", "blurb_ru": "Клеопатра на сцене, бегство по ночным улицам, письмо Маши издалека и тихий конец среди могил."}],
  "ru": {
    "title": "Моя жизнь", "author": "Антон Чехов", "names": dict(zip(K, RU)),
    "note": "Рассказ провинциала. Полный текст в двадцати главах. Названия глав даны для этого издания.",
    "source_note": ("Текст из русской Викитеки («Моя жизнь», по Полному собранию сочинений Чехова, т. 9, через ФЭБ), сверенный с текстом az.lib.ru; убраны только разметка и знаки ударения, исправлены семь очевидных ошибок распознавания. "
                    "Двадцать глав пронумерованы, как в оригинале; названия глав добавлены для этого издания."),
    "contents": "Содержание", "back": "О тексте", "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
    "description": ("Мисаил Полознев, сын городского архитектора, уволен с девятой должности. Он объявляет отцу, что будет жить физическим трудом, и становится маляром: в городе его прозывают «Маленькой пользой», от него отворачиваются все порядочные знакомые, кроме сестры Клеопатры и доктора Благово. "
                    "Он влюбляется в дочь инженера Марию Викторовну, которой нравится мысль о простом труде; они женятся и уходят жить на мельницу к мужикам, и брак, и опыт постепенно рушатся. "
                    "«Рассказ провинциала» (1896) — самая большая повесть Чехова о человеке, пытающемся жить по принципу, и о расстоянии между идеями и людьми."),
    "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА", "hashtags": "#Чехов #аудиокнига #русскаяклассика #общественноедостояние",
    "tags": ["Чехов", "Антон Чехов", "Моя жизнь", "Рассказ провинциала", "аудиокнига", "аудиокнига на русском", "русская классика", "повесть", "слушать книгу"]},
}
assert set(B["art"].values()) == set(NAMES) == set(ALT)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json written")

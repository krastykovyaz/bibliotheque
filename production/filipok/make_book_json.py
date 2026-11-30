import json, sys
sys.path.insert(0, ".")
import make_art_filipok as A
sc = json.load(open("scenes.json"))
ALT = {n: v[1] for n, v in A.REG.items()}
FOCUS = {n: v[2] for n, v in A.REG.items()}
FX = {n: v[3] for n, v in A.REG.items() if v[3]}
NAMES = {"I": "Left at Home", "II": "The Dogs", "III": "At the School Door", "IV": "The Teacher", "V": "The Letters"}
NAMES_RU = {"I": "Дома", "II": "Собаки", "III": "У дверей школы", "IV": "Учитель", "V": "Буквы"}
ART = {"I": "1_cap", "II": "3_street", "III": "6_door", "IV": "8_teacher", "V": "10_letters"}
FIG = [  # part, after paragraph, art, English caption, Russian caption
 ("I", 1, "2_stove", "Father is in the forest, Mother is at work, and Grandmother is asleep on the stove.", "Отец в лесу, мать на работе, а бабушка спит на печке."),
 ("III", 2, "7_classroom", "The school is full of children, and the teacher in the red scarf walks among them.", "Школа полна ребят, а посередине ходит учитель в красном шарфе."),
 ("V", 4, "11_boast", "“I am ever so quick!” says Filipok.", "«Я страсть какой ловкий!» — говорит Филипок."),
]
b = {
 "slug": "filipok", "prefix": "Filipok", "lang": "en", "title": "Filipok",
 "author": "Leo Tolstoy", "author_ru": "Лев Толстой", "year": 1875, "title_original": "Филипок",
 "publication_note": "a short true story («быль») for children, 1875",
 "source_note": "Text from ru.wikisource.org, page «Филипок (Толстой)» (the source named there: the Russian Virtual Library, rvb.ru, edition of 1982).",
 "translated_from": "the Russian original",
 "parts": list(NAMES), "names": NAMES, "art": ART, "art_alt": ALT, "focus": FOCUS, "fx": FX, "scenes": sc,
 "figures": [{"part": p, "after": a, "art": n, "caption": c, "caption_ru": cr} for p, a, n, c, cr in FIG],
 "glossary": [
  ["Filipok", "the little, affectionate form of the name Philip, used for a small boy."],
  ["Kostyushka", "the affectionate form of Kostya, which is short for Konstantin: Filipok's older brother."],
  ["Zhuchka and Volchok", "dogs' names: Zhuchka means “little beetle”, a usual name for a small dog, and Volchok means “little wolf”."],
  ["stove", "in a Russian village house a big brick stove warmed the whole room, and grandmothers liked to sleep on the warm top of it."],
  ["village school", "in Tolstoy's time a village school was often one room, where children of different ages sat together and one teacher taught them all."],
  ["spelling the name", "children learned to read by saying each letter and then the syllable it makes. Filipok gets the syllables of his name a little mixed up, and that is why everyone smiles."],
  ["the prayer to the Mother of God", "a short prayer that Russian children learned by heart; Filipok says it with all the words in the wrong places."]],
 "thumb_art": "8_teacher", "thumb_position": "78% 65%", "thumb_sub": "A SHORT STORY FOR CHILDREN<br>FULL-CAST AUDIOBOOK",
 "cover_bg": ["#ffe6c0", "#fff6e0"],
 "kids": True,
 "summary": "Little Filipok wants to go to school like the big children, but his mother says he is too small. One day he goes anyway, past barking dogs and through his own shyness. A warm, true little story by Leo Tolstoy, for children and for listening together.",
 "site_description": "All the children go to school, and little Filipok wants to go too, but his mother says he is too small. When the house is empty he puts on his father's big cap and sets off by himself. He runs from two barking dogs, he is afraid of the teacher, and he is too shy to say a word. Leo Tolstoy's short true story of 1875, for children and for listening together, in a full-cast English audiobook with a free illustrated PDF.",
 "tags": ["Tolstoy", "Leo Tolstoy", "Filipok", "short story", "bedtime story", "story for kids", "children's audiobook", "audiobook", "full cast audiobook", "going to school", "Russian literature", "public domain", "English audiobook"],
 "hashtags": "#kidsstory #bedtimestory #audiobook #Tolstoy #publicdomain",
 "playlist": "PLVuswr3XMg9E",
 "text_note": "",
 "ru": {"title": "Филипок", "author": "Лев Толстой", "names": NAMES_RU,
  "note": "Быль Льва Толстого (1875) в издании для чтения вслух, с иллюстрациями.",
  "source_note": "Текст с ru.wikisource.org, страница «Филипок (Толстой)»; источник, указанный на странице: Русская виртуальная библиотека (rvb.ru), издание 1982 года.",
  "contents": "Содержание", "back": "О тексте",
  "small": "Текст рассказа находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Все ребята идут в школу, и маленький Филипок хочет с ними, но мать говорит, что он ещё мал. Когда дома никого нет, он надевает отцовскую шапку и идёт один: мимо злых собак, мимо страха перед учителем. Короткая быль Льва Толстого (1875), чтобы слушать вместе с детьми.",
  "hashtags": "#рассказдлядетей #аудиокнига #длядетей #Филипок #Толстой #русскаялитература",
  "thumb_sub": "РАССКАЗ ДЛЯ ДЕТЕЙ<br>АУДИОКНИГА",
  "tags": ["Толстой", "Лев Толстой", "Филипок", "рассказы Толстого для детей", "рассказ для детей", "быль", "аудиокнига для детей", "аудиорассказ", "слушать рассказ", "школа", "русская литература"]},
 "shot_seconds": 9,
}
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(sc), "scenes;", len(FIG), "figures;", len(ART), "openings")

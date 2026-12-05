import json, sys
sys.path.insert(0, ".")
import make_art_lion as A
sc = json.load(open("scenes.json"))
ALT = {n: v[1] for n, v in A.REG.items()}
FOCUS = {n: v[2] for n, v in A.REG.items()}
FX = {n: v[3] for n, v in A.REG.items() if v[3]}
NAMES = {"I": "A New Friend", "II": "A Year in One Cage", "III": "The Lion's Sorrow"}
NAMES_RU = {"I": "Новый друг", "II": "Год в одной клетке", "III": "Горе льва"}
ART = {"I": "1_london", "II": "6_sleep", "III": "9_farewell"}
FIG = [  # part, after paragraph, art, English caption, Russian caption
 ("I", 2, "2_carried", "A man carries a little dog to the show.", "Человек несёт собачку в зверинец."),
 ("I", 5, "4_play", "The little dog lies on her back and wags her tail, and the lion touches her with his paw.", "Собачка лежит на спине и машет хвостиком, а лев трогает её лапой."),
 ("I", 8, "5_meat", "The lion leaves a piece of meat for the little dog.", "Лев оставляет собачке кусок мяса."),
 ("II", 2, "7_friends", "Now the little dog lives in the same cage with the lion.", "Теперь собачка живёт в одной клетке со львом."),
 ("II", 3, "8_gentleman", "The lion will not let anyone take his little friend away.", "Лев никому не отдаёт свою собачку."),
 ("III", 2, "10_sorrow", "The lion cannot bear the loss of his friend.", "Лев не может перенести потерю друга."),
 ("III", 4, "11_five_days", "He lies quietly beside the little dog, holding her in his paws.", "Он тихо лежит рядом с собачкой, обняв её лапами."),
]
b = {
 "slug": "the-lion-and-the-little-dog", "prefix": "The_Lion_and_the_Little_Dog", "lang": "en", "title": "The Lion and the Little Dog",
 "author": "Leo Tolstoy", "author_ru": "Лев Толстой", "year": 1880, "title_original": "Лев и собачка",
 "publication_note": "a short true story («быль») for children, 1880",
 "source_note": "Text from ru.wikisource.org, page «Лев и собачка (Толстой)» (the source named there: the Russian Virtual Library, rvb.ru, Tolstoy's Complete Works, vol. 10).",
 "translated_from": "the Russian original",
 "parts": list(NAMES), "names": NAMES, "art": ART, "art_alt": ALT, "focus": FOCUS, "fx": FX, "scenes": sc,
 "figures": [{"part": p, "after": a, "art": n, "caption": c, "caption_ru": cr} for p, a, n, c, cr in FIG],
 "glossary": [
  ["menagerie", "a travelling show of wild animals, kept in cages, which people paid to see. In Tolstoy's time there were no big zoos for everyone, so such shows came to the towns."],
  ["keeper", "the man who owned the show and looked after the animals; in the story he is called the master of the menagerie."],
  ["bristled", "when an animal is angry or protective, the hair on its neck and back stands up. The lion's mane stands up when someone wants to take his friend away."],
  ["gentleman", "in Tolstoy's Russian, a «барин»: a rich man of the old days, an owner of land and servants."],
  ["a true story", "Tolstoy called this kind of tale a «быль»: something that was told as having really happened. It comes from his reading books for children, where he put short true stories for the youngest readers."]],
 "thumb_art": "7_friends", "thumb_position": "55% 70%", "thumb_sub": "A SHORT STORY FOR CHILDREN<br>ENGLISH AUDIOBOOK",
 "cover_bg": ["#ffe6b8", "#fff6e0"],
 "kids": True,
 "summary": "A little dog is thrown into a lion's cage, and instead of harming her the lion becomes her friend. A short, true and very moving story by Leo Tolstoy, for children and for listening together with a grown-up.",
 "site_description": "In a London show of wild animals a little stray dog is put into the lion's cage, and she is sure that the end has come. But the lion only sniffs her, touches her with his paw, and shares his meat. They live together for a whole year, until one sad day. Leo Tolstoy's short true story of 1880 about friendship and loyalty, for children and for listening together, in a warm English audiobook with a picture on every page.",
 "tags": ["Tolstoy", "Leo Tolstoy", "The Lion and the Little Dog", "short story", "bedtime story", "story for kids", "children's audiobook", "audiobook", "friendship story", "animal story", "Russian literature", "public domain", "English audiobook"],
 "hashtags": "#kidsstory #bedtimestory #audiobook #Tolstoy #publicdomain",
 "playlist": "PLVuswr3XMg9E",
 "text_note": "",
 "ru": {"title": "Лев и собачка", "author": "Лев Толстой", "names": NAMES_RU,
  "note": "Быль Льва Толстого (1880) в издании для чтения вслух, с иллюстрациями.",
  "source_note": "Текст с ru.wikisource.org, страница «Лев и собачка (Толстой)»; источник, указанный на странице: Русская виртуальная библиотека (rvb.ru).",
  "contents": "Содержание", "back": "О тексте",
  "small": "Текст рассказа находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "В лондонском зверинце маленькую собачку бросают в клетку ко льву. Но лев не трогает её: он нюхает её, играет с ней и делится мясом. Они живут вместе целый год. Короткая быль Льва Толстого (1880) о дружбе и верности, чтобы слушать вместе с детьми.",
  "hashtags": "#рассказдлядетей #аудиокнига #длядетей #Толстой #русскаялитература",
  "thumb_sub": "РАССКАЗ ДЛЯ ДЕТЕЙ<br>АУДИОКНИГА",
  "tags": ["Толстой", "Лев Толстой", "Лев и собачка", "рассказы Толстого для детей", "рассказ для детей", "быль", "аудиокнига для детей", "аудиорассказ", "слушать рассказ", "дружба", "русская литература"]},
 "shot_seconds": 7,
}
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(sc), "scenes;", len(FIG), "figures;", len(ART), "openings")

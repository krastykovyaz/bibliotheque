import json, sys
sys.path.insert(0, ".")
import make_art_frog as A
sc = json.load(open("scenes.json"))
ALT = {n: v[1] for n, v in A.REG.items()}
FOCUS = {n: v[2] for n, v in A.REG.items()}
FX = {n: v[3] for n, v in A.REG.items() if v[3]}
NAMES = {"I": "Rain in the Marsh", "II": "The Frog's Clever Idea", "III": "Over the Villages", "IV": "“It Is I!”"}
NAMES_RU = {"I": "Дождь в болоте", "II": "Хитрая выдумка", "III": "Над деревнями", "IV": "«Это я!»"}
ART = {"I": "01_marsh", "II": "05_asks", "III": "10_proud", "IV": "14_fall"}
FIG = [  # part, after paragraph, art, English caption, Russian caption
 ("I", 4, "02_snag", "The frog sits on the old snag and enjoys the warm drizzle.", "Лягушка сидит на коряге и наслаждается тёплым дождиком."),
 ("I", 7, "04_ducks_land", "The ducks come down in the marsh, and the frog peeks out.", "Утки спустились в болото, а лягушка выглядывает."),
 ("II", 5, "06_south", "“And are there plenty of midges and gnats there?”", "«А много ли там мошек и комаров?»"),
 ("II", 13, "07_thinking", "Under the water the frog thinks for five minutes.", "Под водой лягушка думает пять минут."),
 ("II", 15, "09_flight", "Two ducks carry the stick, and the frog hangs on in the middle.", "Две утки несут прутик, а лягушка висит посередине."),
 ("III", 4, "11_villages", "Over the reaped fields and the villages full of haystacks.", "Над сжатыми полями и деревнями со скирдами."),
 ("III", 7, "12_low", "“Look, look! Ducks are carrying a frog!”", "«Смотрите, смотрите! Утки лягушку несут!»"),
 ("III", 9, "13_grownups", "“What a wonder!” cry the grown-ups.", "«Вот чудо-то!» — кричат взрослые."),
 ("IV", 4, "15_pond", "Splash! The frog lands in the muddy village pond.", "Бултых! Лягушка упала в грязный деревенский пруд."),
 ("IV", 6, "16_tale", "She tells the village frogs her wonderful story.", "Она рассказывает деревенским лягушкам свою чудную историю."),
 ("IV", 8, "17_ducks_go", "The ducks never came back.", "Но утки уж никогда не вернулись."),
]
b = {
 "slug": "the-frog-traveller", "prefix": "The_Frog_Traveller", "lang": "en", "title": "The Frog Traveller",
 "author": "Vsevolod Garshin", "author_ru": "Всеволод Гаршин", "year": 1887, "title_original": "Лягушка-путешественница",
 "publication_note": "a tale for children, 1887",
 "source_note": "Text from ru.wikisource.org, page «Лягушка-путешественница (Гаршин)» (the source named there: Maxim Moshkov's library, az.lib.ru; first printed in the magazine «Rodnik», 1887).",
 "translated_from": "the Russian original",
 "parts": list(NAMES), "names": NAMES, "art": ART, "art_alt": ALT, "focus": FOCUS, "fx": FX, "scenes": sc,
 "figures": [{"part": p, "after": a, "art": n, "caption": c, "caption_ru": cr} for p, a, n, c, cr in FIG],
 "glossary": [
  ["snag", "an old tree trunk or a big branch that sticks up out of the water of a pond or a marsh."],
  ["marsh", "a wet, soft place full of reeds, where frogs, ducks and midges like to live."],
  ["the South", "the warm lands far away where many birds spend the winter, because the north gets too cold for them."],
  ["verst", "an old Russian measure of distance, a little more than a kilometre: three thousand versts is a very long journey, about two thousand miles."],
  ["flail", "a wooden tool, a stick that swings on a short rope, with which villagers beat the ears of grain to get the seeds out. This work is called threshing."],
  ["haystack", "a big, round heap of hay or of sheaves of grain, piled up in the field after the harvest."],
  ["paper puppet", "a toy made of paper with a string, whose arms and legs jump about when you pull it. That is how the frog dangles."],
  ["Ladies Ducks", "a very polite way of speaking: the frog is being careful with the big strangers."]],
 "thumb_art": "09_flight", "thumb_position": "60% 40%", "thumb_sub": "A TALE FOR CHILDREN<br>FULL-CAST AUDIOBOOK",
 "cover_bg": ["#bfe4f6", "#fff2d6"],
 "kids": True,
 "summary": "A clever, boastful little frog wants to fly south with the ducks, and she thinks of a splendid way: she will hang on to a stick that two ducks carry. But what happens when she cannot keep her wonderful secret? A gentle, funny tale by Vsevolod Garshin, for children and for listening together.",
 "site_description": "On a rainy autumn day a flock of ducks lands in a marsh, and a little frog hears about the warm South. She wants to go too, but she has no wings. After five minutes of thinking in the mud she has a splendid idea: two ducks will carry a stick in their beaks, and she will hang on to the middle. All she must do is keep her mouth shut. Vsevolod Garshin's funny and warm tale of 1887, for children and for listening together, in a full-cast English audiobook with a free illustrated PDF.",
 "tags": ["Garshin", "Vsevolod Garshin", "The Frog Traveller", "The Frog and the Ducks", "fairy tale", "bedtime story", "story for kids", "children's audiobook", "audiobook", "full cast audiobook", "Russian literature", "public domain", "English audiobook"],
 "hashtags": "#kidsstory #bedtimestory #audiobook #Garshin #publicdomain",
 "playlist": "PLVuswr3XMg9E",
 "text_note": "",
 "ru": {"title": "Лягушка-путешественница", "author": "Всеволод Гаршин", "names": NAMES_RU,
  "note": "Сказка Всеволода Гаршина (1887) в издании для чтения вслух, с иллюстрациями.",
  "source_note": "Текст с ru.wikisource.org, страница «Лягушка-путешественница (Гаршин)»; источник, указанный на странице: Библиотека Максима Мошкова (az.lib.ru); впервые — в журнале «Родник», 1887.",
  "contents": "Содержание", "back": "О тексте",
  "small": "Текст сказки находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Дождливым осенним днём на болото садится стая уток, и лягушка-квакушка узнаёт про тёплый юг. Крыльев у неё нет, но, подумав пять минут в иле, она придумывает превосходный способ: две утки понесут в клювах прутик, а она прицепится посередине. Нужно только молчать. Весёлая и тёплая сказка Всеволода Гаршина (1887), чтобы слушать вместе с детьми.",
  "hashtags": "#сказкадлядетей #аудиокнига #длядетей #Гаршин #лягушкапутешественница #русскаялитература",
  "thumb_sub": "СКАЗКА ДЛЯ ДЕТЕЙ<br>АУДИОКНИГА",
  "tags": ["Гаршин", "Всеволод Гаршин", "Лягушка-путешественница", "сказки Гаршина", "сказка для детей", "аудиосказка", "аудиокнига для детей", "слушать сказку", "лягушка и утки", "русская литература"]},
 "shot_seconds": 12,
}
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(sc), "scenes;", len(FIG), "figures;", len(ART), "openings")

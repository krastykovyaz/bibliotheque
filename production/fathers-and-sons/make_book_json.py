#!/usr/bin/env python3
"""Writes translation_en.json and book.json for Fathers and Sons (no voice scripts yet: voicing comes later)."""
import json
en = json.load(open("raw/en_paras_fixed.json", encoding="utf-8"))
json.dump(en, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
PARTS = list(en)
N = {  # part: (EN name, RU name)
 "I": ("Waiting at the Posting-House", "Ожидание на постоялом дворе"), "II": ("Arkady Brings a Friend", "Аркадий привозит друга"),
 "III": ("The Road to Marino", "Дорога в Марьино"), "IV": ("Uncle Pavel", "Дядя Павел Петрович"),
 "V": ("The Morning After", "Утро в Марьине"), "VI": ("First Clash with Pavel Petrovich", "Первая стычка с Павлом Петровичем"),
 "VII": ("The Story of Pavel Petrovich", "История Павла Петровича"), "VIII": ("Fenichka’s Room", "У Фенечки"),
 "IX": ("Bazarov and Fenichka", "Базаров и Фенечка"), "X": ("The Quarrel over Tea", "Спор за чаем"),
 "XI": ("Nikolai in the Arbour", "Николай Петрович в беседке"), "XII": ("The Governor’s Town", "Губернский город"),
 "XIII": ("Madame Kukshin", "Кукшина"), "XIV": ("The Governor’s Ball", "Губернаторский бал"),
 "XV": ("Anna Sergeevna Odintsova", "Анна Сергеевна Одинцова"), "XVI": ("Nikolskoe", "Никольское"),
 "XVII": ("Two Weeks at Nikolskoe", "Две недели в Никольском"), "XVIII": ("The Declaration", "Объяснение"),
 "XIX": ("Leaving Nikolskoe", "Отъезд из Никольского"), "XX": ("The Bazarovs’ House", "В доме Базаровых"),
 "XXI": ("Bazarov at Home", "Базаров дома"), "XXII": ("Back at Nikolskoe", "Снова в Никольском"),
 "XXIII": ("Bazarov Alone at Marino", "Базаров один в Марьине"), "XXIV": ("The Duel", "Дуэль"),
 "XXV": ("Katia and Arkady", "Катя и Аркадий"), "XXVI": ("The Portico", "Портик"),
 "XXVII": ("The Illness", "Болезнь Базарова"), "XXVIII": ("Epilogue", "Эпилог")}
ART = {"I": "01_posting_house", "III": "03_road_to_marino", "V": "05_frogs_at_the_pond", "VII": "07_pavel_study", "IX": "09_arbour_and_baby", "X": "10_samovar_dispute",
       "XI": "11_arbour_at_dusk", "XIII": "13_kukshina_room", "XIV": "14_governors_ball", "XVI": "16_nikolskoe_manor", "XVIII": "18_night_study", "XX": "20_parents_house",
       "XXIV": "24_duel_grove", "XXV": "25_ash_tree_bench", "XXVII": "27_deathbed", "XXVIII": "28_cemetery"}
ALT = json.load(open("art/alt.json", encoding="utf-8"))
EPS = [  # (from, to, title, title_ru, blurb, blurb_ru, thumb art)
 ("I", "V", "The Young Doctor Arrives", "Приезд", "May 1859. Arkady Kirsanov comes home from the university with his friend Bazarov, a medical student who believes in nothing. At Marino, his gentle father and his elegant uncle meet the first “nihilist” of their lives.",
  "Май 1859 года. Аркадий Кирсанов возвращается из университета с другом Базаровым, студентом-медиком, который ни во что не верит. В Марьине мягкий отец и изысканный дядя впервые встречают «нигилиста».", "03_road_to_marino"),
 ("VI", "IX", "Pavel Petrovich’s Secret", "Тайна Павла Петровича", "Bazarov’s first clash with Pavel Petrovich, the story of Pavel’s lost love, a young mother with a baby in a small wing of the house, and the doctor’s first visit to her.",
  "Первая стычка Базарова с Павлом Петровичем, история несчастной любви Павла Петровича, молодая мать с младенцем во флигеле и первый визит к ней доктора.", "07_pavel_study"),
 ("X", "XII", "Everything Denied", "Всё отрицать", "The great evening quarrel over tea: art, nature, the people, and “deny everything”. Then Nikolai’s lonely hour in the arbour, and the friends set off for the provincial town.",
  "Большой вечерний спор за чаем: искусство, природа, народ и «всё отрицать». Затем одинокий час Николая Петровича в беседке, и друзья едут в губернский город.", "10_samovar_dispute"),
 ("XIII", "XVI", "Madame Odintsova", "Госпожа Одинцова", "In the town the friends meet the emancipated Madame Kukshin and then, at the Governor’s ball, a calm, beautiful widow who draws both of them to her estate at Nikolskoe.",
  "В городе друзья знакомятся с «эмансипированной» Кукшиной, а на губернаторском балу с спокойной красавицей-вдовой, которая приглашает обоих в Никольское.", "14_governors_ball"),
 ("XVII", "XIX", "The Declaration", "Объяснение", "A fortnight at Nikolskoe: the two friends in the house of an unmarried widow and her young sister. The strong man of science finds that he is in love, says so, and is refused.",
  "Две недели в Никольском. Сильный человек науки обнаруживает, что влюблён, признаётся и получает отказ.", "18_night_study"),
 ("XX", "XXI", "The Old Parents", "Старики Базаровы", "Bazarov brings Arkady to his parents’ poor country house, where an old army doctor and his anxious wife wait to adore a son who cannot bear to be adored.",
  "Базаров привозит Аркадия в бедный дом родителей: старый лекарь и его тревожная жена ждут, чтобы обожать сына, который не выносит обожания.", "20_parents_house"),
 ("XXII", "XXIII", "The Kiss in the Arbour", "Поцелуй в беседке", "The friends call again at Nikolskoe, quarrel and part. Bazarov goes back to Marino alone and, one day in the garden, kisses Fenichka.",
  "Друзья ещё раз заезжают в Никольское, ссорятся и расстаются. Базаров один возвращается в Марьино и целует Фенечку в саду.", "09_arbour_and_baby"),
 ("XXIV", "XXIV", "The Duel", "Дуэль", "Pavel Petrovich challenges Bazarov to a duel. The chapter runs from the cold formal visit to the dawn in the birch grove.",
  "Павел Петрович вызывает Базарова на дуэль: от холодного официального визита до рассвета в берёзовой роще.", "24_duel_grove"),
 ("XXV", "XXVI", "Katia, the Portico and the Last Talk", "Катя, портик и последний разговор", "Arkady and Katia find one another under the ash tree at Nikolskoe, while Bazarov and Madame Odintsova have their last, quiet conversation.",
  "Аркадий и Катя находят друг друга под ясенем в Никольском, а Базаров и Одинцова ведут последний тихий разговор.", "25_ash_tree_bench"),
 ("XXVII", "XXVIII", "The Illness and the Grave", "Болезнь и могила", "Bazarov returns to his parents, helps his father with the patients, cuts himself, and must face what he does not believe in. A short epilogue tells what became of everyone.",
  "Базаров возвращается к родителям, помогает отцу с больными, ранит себя и должен встретить то, во что не верит. Короткий эпилог рассказывает о судьбе остальных.", "27_deathbed"),
]
episodes = [{"title": t, "from_part": a, "to_part": b, "thumb_art": th, "blurb": bl, "title_ru": tr, "blurb_ru": blr} for a, b, t, tr, bl, blr, th in EPS]
GLOSS = [
 ["Russian names", "Each person has a first name, a patronymic from the father’s name and a surname: Nikolai Petrovitch Kirsanov is Nikolai, son of Peter. Friends use short forms: Arkady is “Arkasha”, Fenichka is “Dunia”-style pet name “Thenichka” here. Hogarth writes the Russian letter ф as “th”, so Fenichka is “Thenichka”, Fedot “Thedot”, and Evgeny Bazarov’s father is “Vasili Ivanitch”."],
 ["Barin", "The Russian word for gentleman or landowner, used by servants and peasants."],
 ["Tarantass", "A heavy four-wheeled travelling carriage without springs, drawn by two or three horses."],
 ["Posting-house", "An inn on the high road where travellers changed horses."],
 ["Verst, desiatin", "A verst is about two thirds of a mile (1.07 km); a desiatin is 2.86 acres (1.09 hectares)."],
 ["Souls", "A landowner’s estate was counted in “souls”, meaning male serfs. Nikolai Petrovitch has about two hundred."],
 ["Nihilist", "A man who bows to no authority and accepts no principle on faith (Arkady defines the word for his father and uncle; Bazarov lives it). In 1859-62 it was a new, shocking word, and this novel made it famous."],
 ["Emancipation of the serfs", "Alexander II freed the serfs in 1861. The story is set in 1859, when the change was expected and the old landowners were already afraid of it."],
 ["Tchinovnik", "A civil servant with an official rank, part of the Tsarist service ladder."],
 ["Marino, Nikolskoe", "The Kirsanov estate (also “New Settlement” or “Bobyl’s Farm”) and the estate of Madame Odintsova. Both are fictional places."],
    ["Translator’s notes", "The English text is C. J. Hogarth’s 1921 version; its short notes on foreign names and places have been left out of the text, and the most useful are repeated here."],
]
# fix the first gloss entry cleanly
GLOSS[0][1] = ("Each person has a first name, a patronymic from the father’s name and a surname: Nikolai Petrovitch Kirsanov is Nikolai, son of Peter. Friends use pet forms (Arkady is “Arkasha”). "
               "Hogarth writes the Russian letter ф as “th”, so Fenichka is “Thenichka” and the posting-house keeper Fedot is “Thedot”.")
B = {
 "slug": "fathers-and-sons", "prefix": "Fathers_and_Sons", "lang": "en", "title": "Fathers and Sons", "author": "Ivan Turgenev", "author_ru": "Иван Тургенев",
 "year": 1862, "title_original": "Отцы и дети",
 "publication_note": "first published in «The Russian Messenger» (Русский вестник), February 1862",
 "source_note": ("Russian text from az.lib.ru (the Khudozhestvennaya literatura edition, Moscow, 1979; OCR by Zmiy), twelve missing French accents restored, the editors’ translations of foreign words in braces left out. "
                 "English text: «Fathers and Sons», translated by C. J. Hogarth (London: J. M. Dent / New York: E. P. Dutton, 1921), from Project Gutenberg, ebook #47935; public domain in the United States (published 1921). "
                 "The translator’s footnotes are left out of the text and the useful ones are in the notes at the end."),
 "translated_from": "the Russian original (existing English translation by C. J. Hogarth, 1921; Project Gutenberg #47935)",
 "translation_credit": {"translator": "C. J. Hogarth", "year": 1921, "work": "Fathers and Sons", "publisher": "J. M. Dent & Sons, London / E. P. Dutton & Co., New York",
   "source": "Project Gutenberg ebook #47935", "gutenberg_id": 47935, "url": "https://www.gutenberg.org/ebooks/47935",
   "status": "public domain in the United States (published in 1921, before 1929); Project Gutenberg gives it as public domain in the USA",
   "edits": "typography only: line breaks joined, italics marks and footnote marks dropped, the translator’s introduction and footnotes left out of the text; the translator’s romanisation (th for the Russian f: Thenichka, Thedot) and spelling are kept"},
 "parts": PARTS, "names": {k: v[0] for k, v in N.items()}, "art": ART, "art_alt": ALT, "glossary": GLOSS,
 "thumb_art": "03_road_to_marino", "thumb_position": "50% 50%", "thumb_sub": "A NOVEL<br>AUDIOBOOK", "cover_bg": ["#2a2018", "#8a6a3c"],
 "summary": "May 1859: a young graduate brings his friend, the doctor and self-declared nihilist Bazarov, home to his father’s estate. Pavel Petrovich, Arkady’s elegant uncle, cannot stand him. Turgenev’s most famous novel of two generations, of love that does not obey theory, and of a man who denies everything and cannot deny death.",
 "site_description": ("Arkady Kirsanov, just graduated from St Petersburg, comes back to his father’s small estate with his friend Bazarov, a future doctor who calls himself a nihilist and believes only in science and frogs. "
   "Bazarov’s contempt for art, tradition and feeling enrages Arkady’s uncle Pavel Petrovich, a stiff old dandy and a liberal of the 1840s, and the quarrel between the generations runs through the whole summer. "
   "The friends visit a provincial town and the estate of the cool, beautiful widow Anna Odintsova, with whom Bazarov falls hopelessly in love; they go to Bazarov’s poor old parents; a duel, a kiss in a garden and two weddings follow. "
   "Turgenev’s 1862 novel (28 chapters, about 78,000 words in this English version) gave the word “nihilist” to the world and was attacked by the left and the right alike. "
   "English text by C. J. Hogarth (1921, public domain), set against the Russian original, which you can read in the Russian edition."),
 "tags": ["Turgenev", "Ivan Turgenev", "Fathers and Sons", "Fathers and Children", "Otsy i deti", "nihilist", "audiobook", "Russian literature", "classic literature", "19th century novel", "public domain", "English audiobook"],
 "hashtags": "#Turgenev #FathersAndSons #audiobook #classicliterature #russianliterature #publicdomain",
 "episodes": episodes,
 "ru": {"title": "Отцы и дети", "author": "Иван Тургенев", "names": {k: v[1] for k, v in N.items()},
   "note": "Роман 1862 года. Полный текст в двадцати восьми главах. Издание для чтения с оригинальными иллюстрациями; названия глав придуманы для этого издания.",
   "source_note": "Текст с az.lib.ru (И. С. Тургенев, «Накануне. Отцы и дети», М.: Художественная литература, 1979; распознавание Zmiy). Восстановлены пропущенные во французских словах знаки ударения (двенадцать мест), редакторские переводы иностранных слов в фигурных скобках опущены; в этой копии нет буквы ё. Английский перевод издания: К. Дж. Хогарт, 1921, Project Gutenberg №47935.",
   "contents": "Содержание", "back": "О тексте", "small": "Текст романа находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": ("Май 1859 года. Аркадий Кирсанов, только что окончивший университет, привозит в имение отца своего друга Базарова, будущего врача, который называет себя нигилистом и верит только в науку и лягушек. "
     "Презрение Базарова к искусству, традиции и чувству выводит из себя дядю Аркадия, Павла Петровича, чопорного щёголя и либерала сороковых годов, и спор поколений тянется всё лето. "
     "Друзья едут в губернский город и в имение спокойной красавицы-вдовы Анны Одинцовой, в которую Базаров безнадёжно влюбляется, затем к бедным старикам Базаровым; следуют дуэль, поцелуй в саду и две свадьбы. "
     "Роман Тургенева (1862) подарил миру слово «нигилист» и подвергся нападкам и слева, и справа."),
   "thumb_sub": "РОМАН<br>АУДИОКНИГА", "hashtags": "#Тургенев #Отцыидети #аудиокнига #русскаяклассика #общественноедостояние",
   "tags": ["Тургенев", "Иван Тургенев", "Отцы и дети", "нигилист", "Базаров", "аудиокнига", "аудиокнига на русском", "русская классика", "роман", "слушать книгу"]},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json written:", len(PARTS), "parts,", len(episodes), "episodes")

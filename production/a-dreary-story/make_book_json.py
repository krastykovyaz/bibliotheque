#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI"]
EN = ["A Famous Name", "Visitors and Katya", "Evenings at Katya’s", "Summer", "A Sparrow Night", "Kharkov"]
RU = ["Громкое имя", "Посетители и Катя", "Вечера у Кати", "Лето", "Воробьиная ночь", "Харьков"]

ALT = {
    "01_name": "The old professor in his study, a frock-coat covered with orders and medals, at his desk between two tall bookcases",
    "02_night": "Night in the study: the sleepless professor in a grey dressing-gown sits at his desk under a green lamp, a clock on the wall and the moon in the window",
    "03_wife": "Morning: the professor's stout grey-haired wife stands talking to him as he sits at the tea table with the samovar",
    "04_varya": "The old stout wife in the foreground and, like a pale memory, the slim young Varya in a blue dress beside her, the professor watching",
    "05_liza": "Liza in a rose-coloured coat and little hat with her music, ready for the conservatoire, bids her father good morning at the tea table",
    "06_walk": "A snowy morning: the professor in a hat and overcoat walks past grey houses toward the university building, a street lamp beside him",
    "07_porter": "In the university entrance hall the old soldier-porter Nikolai takes the professor's coat",
    "08_prosector": "The laboratory: the bald prosector Pyotr Ignatyevich bends over a microscope among jars and a skeleton, the professor and the porter standing by",
    "09_procession": "In the corridor the porter carries the atlas, the professor and the prosector follow him toward the bright door of the lecture hall",
    "10_lecture": "The lecture hall, an amphitheatre of students; the professor at his desk raises a hand before the blackboard",
    "11_lecture_weak": "The same hall: tired, the professor leans on the desk beside a glass of water, one hand at his head",
    "12_colleague": "A colleague with hat and stick and the professor bow and smile at each other in the study",
    "13_student": "A failed student with a little beard stands before the professor at his desk, his cap in his hand",
    "14_doctor": "The professor flings up his arm in anger at a young doctor in a black suit with gold spectacles and a white tie",
    "15_katya_child": "Little Katya, a seven-year-old orphan, sits by the table, a dog at her feet, while the professor writes at his desk",
    "16_theatre": "Young Katya among framed portraits of actors speaks with passion about the theatre, the professor looking at his watch",
    "17_katya_letters": "Katya, travelling with her little trunk, stands at the rail of a Volga steamer in the light of a sunrise",
    "17b_letter_reply": "At night under the green lamp the professor writes a long letter; Katya's letter lies beside a photograph of a young man in a broad hat",
    "18_katya_flat": "Katya's flat: little fans on the wall, cushions and low tables, and Katya lying idle on the couch with a book",
    "18b_katya_sofa": "Katya sits silent on the sofa wrapped in a shawl while the professor works at his desk",
    "19_gnekker": "Gnekker, stout and fair, in a short jacket and checked trousers, stands with authority by the piano where Liza sits, the wife smiling",
    "20_dinner": "The dinner table: the professor, Gnekker, Liza and Varya, and the servant Yegor with a white glove at the door",
    "20b_dinner_table": "At the dinner table Varya anxiously watches the plates, Gnekker eats, Liza screws up her eyes, the professor sits gloomily apart",
    "21_kharkov": "In the evening study Varya, a handkerchief at her eyes, begs the professor, who sits with his pipe, to go to Kharkov",
    "22_evening": "Dusk: the professor in an overcoat slips out into the street under the lamps",
    "23_katya_sofa": "The professor comes in through the door and finds Katya lying on a Turkish divan with a book",
    "24_complaint": "In a cosy little room the professor and Katya talk; above his head the faint outline of a crown of kings",
    "25_tea": "Tea at the samovar: the professor tells Katya of the seminary garden, pictured in a cloud with a troika and trees",
    "26_mikhail": "Mikhail Fyodorovich, tall and grey, comes into the room to the tea table where the professor and Katya sit",
    "27_patience": "At night by a lamp Mikhail Fyodorovich lays out a game of patience on a green table, Katya watching, a bottle of champagne beside them",
    "28_students": "Five students in winter coats stand talking in front of the university, snow falling",
    "29_gossip": "Mikhail Fyodorovich and Katya laugh and gossip at the table; their shadows on the wall are two big toads; the professor, furious, raises his arm",
    "30_night_walk": "Night under the stars and the moon: the professor walks alone along a dark road between street lamps",
    "31_dacha": "A cab with the professor and Liza drives past a cemetery with wooden crosses toward the country cottage",
    "32_french_books": "In the blue room of the cottage the professor reads a French book in a yellow cover by the open window",
    "32b_serious_articles": "The professor, small in his chair, is overshadowed by a huge, medalled porter while serious articles with question marks whirl above him",
    "33_porter_visit": "Nikolai the porter, merry, clasps the professor's sleeve by the garden fence while the neat Pyotr Ignatyevich sits at a table",
    "34_dinner_hen": "At dinner the professor glares at Gnekker; in a cloud above him a hen and an eagle",
    "35_outburst": "The professor, fists at his head, shouts; Varya shrinks back and Liza and Gnekker rush in through the door",
    "36_drive": "Katya drives her gig with the professor beside her across green fields",
    "37_mikhail_gate": "At Katya's villa gate Mikhail Fyodorovich waits eagerly in the evening glow as the gig comes up",
    "38_night_terror": "A moonlit night: the professor sits upright in bed with his hand at his chest, afraid",
    "39_liza_room": "In Liza's room Liza in her nightdress sits on the bed in tears, the professor and Varya with a candle beside her",
    "40_katya_window": "Under the window in the moonlight stands Katya in a black dress, while the professor leans out of the lit window",
    "41_kharkov_room": "A bare hotel room in Kharkov: the professor sits on an iron bed holding his cheek, a clock on the wall",
    "42_telegram": "At night a hotel waiter hands the professor a telegram, a candle burning between them",
    "43_dawn": "Dawn in the hotel room: the professor sits with his arms round his knees; in a cloud, a tombstone with golden letters",
    "44_katya_arrives": "Katya sits on a chair sobbing, her hat dangling, letters on the floor; the professor stands helplessly beside her",
    "45_farewell": "A long hotel corridor: Katya in her black dress walks away toward the light and does not look back, the professor at the door",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_name": [[0.5, 0.45], [0.5, 0.3], [0.5, 0.7]], "06_walk": [[0.42, 0.5], [0.8, 0.45], [0.2, 0.55]], "10_lecture": [[0.58, 0.45], [0.3, 0.3], [0.5, 0.78]],
    "11_lecture_weak": [[0.58, 0.5], [0.7, 0.58], [0.3, 0.7]], "17_katya_letters": [[0.28, 0.5], [0.6, 0.78], [0.78, 0.35]], "18_katya_flat": [[0.52, 0.8], [0.15, 0.3], [0.8, 0.8]],
    "30_night_walk": [[0.52, 0.55], [0.8, 0.2], [0.2, 0.4]], "31_dacha": [[0.58, 0.7], [0.82, 0.68], [0.25, 0.65]], "36_drive": [[0.48, 0.74], [0.8, 0.7], [0.35, 0.5]],
    "40_katya_window": [[0.27, 0.45], [0.7, 0.4], [0.5, 0.5]], "43_dawn": [[0.34, 0.5], [0.78, 0.45], [0.8, 0.82]], "45_farewell": [[0.5, 0.5], [0.8, 0.55], [0.77, 0.65]],
    "38_night_terror": [[0.34, 0.65], [0.8, 0.3], [0.5, 0.7]], "25_tea": [[0.8, 0.3], [0.25, 0.6], [0.55, 0.7]], "29_gossip": [[0.2, 0.4], [0.7, 0.35], [0.45, 0.65]],
})
FX = {"06_walk": "snow", "28_students": "snow", "02_night": "flicker", "17b_letter_reply": "flicker", "21_kharkov": "flicker", "27_patience": "flicker", "29_gossip": "flicker",
      "42_telegram": "flicker", "39_liza_room": "flicker", "38_night_terror": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org (the Complete Works of Chekhov, vol. 7, 1985, after the first printing in «Северный вестник», 1889, no. 11), compared word for word with az.lib.ru; "
          "two typing errors of the Wikisource copy were corrected, the editors’ footnotes were left out. The story is numbered I-VI by the author; the chapter titles were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (Полное собрание сочинений Чехова, т. 7, 1985, по первой публикации в «Северном вестнике», 1889, № 11), сверенный слово в слово с az.lib.ru; "
          "исправлены две опечатки Викитеки, примечания составителей опущены. Главы I-VI пронумерованы автором; названия глав сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("A_Dreary_Story_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_name", "II": "12_colleague", "III": "23_katya_sofa", "IV": "31_dacha", "V": "38_night_terror", "VI": "41_kharkov_room"}
FIGS = [fig("07_porter", "Nikolai the porter", "Швейцар Николай"), fig("10_lecture", "The lecture", "Лекция"), fig("05_liza", "Liza", "Лиза"),
        fig("16_theatre", "Katya and the theatre", "Катя и театр"), fig("19_gnekker", "Gnekker", "Гнеккер"), fig("21_kharkov", "“You must go to Kharkov”", "«Вам необходимо съездить в Харьков»"),
        fig("26_mikhail", "Mikhail Fyodorovich", "Михаил Фёдорович"), fig("29_gossip", "The two toads", "Две жабы"), fig("33_porter_visit", "A holiday visit", "Праздничный визит"),
        fig("36_drive", "The drive", "Прогулка в шарабане"), fig("40_katya_window", "Katya at the window", "Катя под окном"), fig("44_katya_arrives", "“What am I to do?”", "«Что мне делать?»"),
        fig("45_farewell", "The black dress", "Чёрное платье")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "a-dreary-story",
    "prefix": "A_Dreary_Story",
    "lang": "en",
    "title": "A Dreary Story",
    "subtitle": "From the Notes of an Old Man",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1889,
    "title_original": "Скучная история",
    "publication_note": "first published in «Северный вестник», 1889, no. 11 (November), signed “Село Лука, Сумск. уезда. 1889”; subtitle “From the Notes of an Old Man”; later in the collection «Хмурые люди»",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": ART,
    "figures": FIGS,
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["privy councillor, Excellency", "the third of the fourteen ranks of the Russian civil service, equal to a general’s; its holder was addressed as “your Excellency”. The professor is one."],
        ["iconostasis", "the screen of icons in an Orthodox church: the students’ joke about the professor’s many orders and decorations."],
        ["Pirogov, Kavelin, Nekrasov", "the surgeon Nikolai Pirogov, the historian and jurist Konstantin Kavelin and the poet Nikolai Nekrasov, real celebrities of the professor’s youth."],
        ["tic", "a nervous twitch of the face; the professor’s illness, which he mentions in the first lines."],
        ["prosector", "the anatomist who prepares the corpses and specimens for a professor’s lectures."],
        ["Skobelev", "General Mikhail Skobelev, the hero of the Russo-Turkish war, who died in 1882; the learned Pyotr Ignatyevich has never heard of him."],
        ["institute", "a boarding school for girls and boys of good family; Katya was sent to one at ten."],
        ["guardian", "a man named in a will to look after the orphan child and her property, as the professor was for Katya."],
        ["“Woe from Wit”", "Griboyedov’s comedy; its hero Chatsky is, in the professor’s view, a man who talks a great deal to fools."],
        ["Arakcheyev", "Count Aleksei Arakcheyev, a gloomy and cruel minister of the early nineteenth century, whose saying about the bad outweighing the good the professor quotes."],
        ["Dobrolyubov", "the critic Nikolai Dobrolyubov, an idol of the radical students; a “Dobrolyubov face” means a thoughtful, earnest one."],
        ["patience", "a game of cards played by one person, known in America as solitaire; Mikhail Fyodorovich lays it out with two packs."],
        ["sparrow night", "a Russian name for a stormy summer night with lightning and thunder."],
        ["Berdichev, Kharkov", "provincial towns of the Russian Empire, the latter a big university city in what is now Ukraine."],
        ["rouble, kopeck", "a rouble is a hundred kopecks; the professor’s family sends their son fifty roubles a month."]],
    "thumb_art": "40_katya_window",
    "thumb_position": "40% 50%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#10131c", "#0a0c12"],
    "summary": "A famous old professor, sixty-two and dying, writes the notes of his last months: sleepless nights, a family he no longer understands, and Katya, his ward, who asks him what she should do with her life. Chekhov’s quiet, merciless study of a man who has everything but a general idea.",
    "site_description": "A famous professor, a privy councillor covered with orders, knows that he has no more than half a year to live. He cannot sleep; his wife talks only of money, his daughter Liza is courting a suspicious suitor, the students he used to love bore him, and the only person to whom he is drawn is Katya, the orphan he brought up, an actress who has failed. In the evenings he goes to her to hear her friend Mikhail Fyodorovich gossip, and in the night of a thunderstorm and a journey to Kharkov he understands what is missing in his whole life, a general idea. A Dreary Story, with its subtitle “From the Notes of an Old Man”, is one of Chekhov’s greatest short novels, told in the first person with a doctor’s dryness and without a drop of consolation. This full-cast reading gives the narrator, Katya, Mikhail Fyodorovich, the professor’s wife Varya, Liza and the rest each a voice of their own.",
    "tags": ["Chekhov", "Anton Chekhov", "A Dreary Story", "A Tedious Story", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #novella #publicdomain",
    "episodes": [
        {"title": "A Famous Name", "from_part": "I", "to_part": "II", "to_paragraph": 52, "thumb_art": "01_name",
         "blurb": "A famous old professor, sleepless and dying, tells how his day goes: his wife’s morning talk about money, Liza, the porter Nikolai, the lecture hall, the visitors, and the orphan Katya who loves the theatre.",
         "title_ru": "Громкое имя",
         "blurb_ru": "Знаменитый старый профессор, больной и бессонный, рассказывает, как проходит его день: утренние разговоры жены о деньгах, Лиза, швейцар Николай, аудитория, посетители и сирота Катя, влюблённая в театр."},
        {"title": "Evenings at Katya’s", "from_part": "II", "from_paragraph": 53, "to_part": "III", "thumb_art": "29_gossip",
         "blurb": "Katya’s life on the stage, her letters and her ruin; Gnekker at the dinner table; the request to go to Kharkov; and the long evenings at Katya’s with Mikhail Fyodorovich, cards, champagne and gossip.",
         "title_ru": "Вечера у Кати",
         "blurb_ru": "Катя на сцене, её письма и её крушение; Гнеккер за обеденным столом; просьба съездить в Харьков; и долгие вечера у Кати с Михаилом Фёдоровичем, картами, шампанским и злословием."},
        {"title": "The Road to Kharkov", "from_part": "IV", "to_part": "VI", "thumb_art": "40_katya_window",
         "blurb": "Summer at the cottage, the professor’s outburst, a sparrow night, Katya at the window, the trip to Kharkov, the telegram and the last meeting with Katya.",
         "title_ru": "Дорога в Харьков",
         "blurb_ru": "Лето на даче, вспышка профессора, воробьиная ночь, Катя под окном, поездка в Харьков, телеграмма и последняя встреча с Катей."}],
    "ru": {
        "title": "Скучная история",
        "subtitle": "Из записок старого человека",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1889 года, «Из записок старого человека». Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Заслуженный профессор, тайный советник и кавалер, знает, что проживёт не больше полугода. Он не спит по ночам; жена говорит только о деньгах, дочь Лиза выходит замуж за подозрительного Гнеккера, студенты, которых он любил, надоели ему, и тянет его только к Кате, сироте, которую он воспитал, неудавшейся актрисе. По вечерам он идёт к ней слушать злословие Михаила Фёдоровича, а в грозовую «воробьиную» ночь и в поездке в Харьков понимает, чего не хватало всей его жизни: общей идеи. «Скучная история», «Из записок старого человека», одна из лучших повестей Чехова, рассказанная от первого лица сухо, по-докторски, без капли утешения. В этом чтении по ролям у рассказчика, Кати, Михаила Фёдоровича, жены профессора Вари, Лизы и остальных свой голос.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Чехов #аудиокнига #русскаяклассика #повесть #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Скучная история", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")

#!/usr/bin/env python3
"""Writes book.json for Three Sisters (run after build_inputs.py and make_art.py)."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV"]
EN = ["Act One · Irina’s Name-Day", "Act Two · A Shrovetide Evening", "Act Three · The Night of the Fire", "Act Four · The Brigade Leaves"]
RU = ["Действие первое · Именины Ирины", "Действие второе · Масленичный вечер", "Действие третье · Ночь пожара", "Действие четвёртое · Бригада уходит"]
ALT = {
    "01_name_day": "In the sitting-room with white pillars the three sisters at midday: Olga in her blue school dress, Masha in black at the table, Irina in white by the window",
    "02_cards": "Evening in the lamplit sitting-room: Irina lays out cards at the table, Masha in black sits opposite, Olga stands by",
    "03_fire": "Night in the sisters’ room with a red glow from the fire at the window: the old nurse Anfisa, Olga, Masha lying on the sofa in black, Irina in white",
    "04_fir_avenue": "An avenue of firs by the river at noon: Irina in white and Baron Tuzenbach face each other",
    "05_vershinin_arrives": "Lieutenant-Colonel Vershinin, moustached, introduces himself to Olga, Irina and Masha in the sitting-room",
    "06_samovar": "Doctor Chebutikin presents a great silver samovar on the table to the astonished sisters",
    "07_piano": "By the piano in the sitting-room Andrey, stout in his frock coat, stands with Natasha in her pink dress",
    "08_masha_vershinin": "By a lamp Masha sits with Vershinin, who stands beside her speaking",
    "09_clock": "Chebutikin has dropped a little clock on the floor; Olga and Kuligin look on in the glow of the fire",
    "10_brother_speaks": "Andrey, standing, speaks to his sisters Olga and Irina in the room lit by the fire outside",
    "11_farewell": "In the avenue of firs Masha and Vershinin say good-bye",
    "12_sisters_end": "In the golden evening light the three sisters stand together in the fir avenue as the brigade’s band plays",
}
TR = json.load(open("translation_en.json", encoding="utf-8"))
ART = {"I": "01_name_day", "II": "02_cards", "III": "03_fire", "IV": "04_fir_avenue"}


def fig(part, par, art, cap, cap_ru):
    """"after" counts the paragraphs that are not '§ ' headings, up to and including paragraph `par` of the act (translation_en.json)"""
    return {"part": part, "after": sum(1 for t in TR[part][:par] if not t.startswith("§ ")), "art": art, "caption": cap, "caption_ru": cap_ru}


FIGS = [
    fig("I", 96, "06_samovar", "“A samovar! That’s awful!”", "«Самовар! Это ужасно!»"),
    fig("I", 172, "05_vershinin_arrives", "“My name is Vershinin.”", "«Вершинин.»"),
    fig("I", 291, "07_piano", "“Oh your youth, your splendid, beautiful youth!”", "«О молодость, чудная, прекрасная молодость!»"),
    fig("II", 64, "08_masha_vershinin", "“Don’t be angry with me.”", "«Не сердитесь на меня.»"),
    fig("III", 78, "09_clock", "“To smithereens!”", "«Вдребезги!»"),
    fig("III", 161, "10_brother_speaks", "“In the first place I’m not Andrey Sergeyevitch, but sir.”", "«Во-первых, я тебе не Андрей Сергеич, а ваше высокоблагородие!»"),
    fig("IV", 176, "11_farewell", "“I wish you every... every....”", "«Я желаю вам всего, всего…»"),
    fig("IV", 254, "12_sisters_end", "“The bands are playing so gaily, so bravely, and one does so want to live!”", "«Музыка играет так весело, бодро, и хочется жить!»"),
]

gl = [
    ["Prosorov, patronymic", "Russians are addressed by first name and patronymic: Andrey Sergeyevitch is Andrey, son of Sergey; Ivan Romanovitch is Ivan, son of Roman. The sisters are Olga, Masha and Irina Sergeyevna."],
    ["name-day", "the feast day of a person’s saint, kept like a birthday; Irina’s is on the fifth of May, and the play opens on it."],
    ["Moscow", "the family lived there until the father, a general, was given a brigade and the family moved to the provincial town eleven years before; going back is the sisters’ dream."],
    ["battery, brigade", "units of the artillery: Vershinin commands a battery, and the brigade that the sisters’ father commanded has a base in the town."],
    ["lieutenant-colonel, captain, sub-lieutenant", "army ranks of the officers who visit the house; Baron Tuzenbach is a lieutenant, Soleni a captain, Fedotik and Rode sub-lieutenants."],
    ["High School", "the town’s secondary school (gymnasium); Olga teaches in the girls’ school, Kuligin in the boys’ school."],
    ["Dobrolyubov", "Nikolay Dobrolyubov (1836-61), a radical Russian literary critic, who died young; the doctor boasts that he has not read his work."],
    ["Nadvorny Sovetnik (court councillor)", "a modest civil-service rank; West notes that it is almost the same as the German Hofrat. Kuligin gives it as his title."],
    ["cheremsha, tchehartma", "cheremsha is wild garlic (ramson), eaten in the Caucasus; Soleni and the doctor argue over a Caucasian dish, tchehartma, which is a roast mutton."],
    ["“your high honour”", "the Russian address «высокоблагородие» for officers and officials of a certain rank; Andrey tells the door-keeper to call him that."],
    ["Lermontov", "Mikhail Lermontov (1814-41), the poet killed in a duel; Soleni compares his own character to Lermontov’s and hints that he can be dangerous."],
    ["Balzac, Berdichev", "Honoré de Balzac was married in the town of Berdichev (now in Ukraine) in 1850, a fact the doctor reads from his newspaper and writes down."],
    ["Shrovetide", "the carnival week before Lent, with sleigh drives and masked visitors who go from house to house; in Act Two the maskers are expected but Natasha sends them away."],
    ["troika", "a carriage or sleigh drawn by three horses, hired for outings; Protopopov, the chairman of the district council, drives up with one to take Natasha out."],
    ["council (zemstvo)", "the elected district administration; Andrey is its secretary and then a member, and the door-keeper Ferapont is its messenger."],
    ["Chita, Poland", "far-off garrison towns, Chita in Siberia beyond Lake Baikal and Poland in the west, to which the brigade may be sent."],
]

EP = [("I", "I", "01_name_day", "Irina’s Name-Day", "Именины Ирины",
       "Midday on the fifth of May, a year after their father’s death: the three Prosorov sisters dream of going back to Moscow while officers, the old doctor and the new battery commander come to congratulate Irina.",
       "Полдень пятого мая, год спустя после смерти отца: три сестры Прозоровы мечтают вернуться в Москву, а офицеры, старый доктор и новый батарейный командир приходят поздравить Ирину."),
      ("II", "II", "02_cards", "A Shrovetide Evening", "Масленичный вечер",
       "Two years on, Natasha rules the house, Andrey gambles at the club, Masha and Vershinin talk of life in two hundred years, and the masked visitors are sent away.",
       "Прошло время: Наташа хозяйничает в доме, Андрей играет в клубе, Маша и Вершинин говорят о жизни через двести лет, а ряженых отправляют назад."),
      ("III", "III", "03_fire", "The Night of the Fire", "Ночь пожара",
       "A fire in the town: everyone is awake, Chebutikin breaks the clock, Masha confesses her love, Irina cries to go to Moscow and Andrey admits what he has done.",
       "Пожар в городе: никто не спит, Чебутыкин разбивает часы, Маша признаётся в любви, Ирина рвётся в Москву, а Андрей говорит, что наделал."),
      ("IV", "IV", "04_fir_avenue", "The Brigade Leaves", "Бригада уходит",
       "The brigade is leaving. Farewells in the garden, a duel in the wood, and three sisters who learn that they must go on living and working.",
       "Бригада уходит. Прощания в саду, поединок в лесу и три сестры, которым остаётся жить и работать.")]

SRC_EN = ("Russian text from ru.wikisource.org (the text of the Complete Works of A. P. Chekhov, vol. 13, Moscow, 1978, via feb-web.ru); only plain markup errors are mended "
          "(one stray bracket, one unmarked stage direction set as a direction, one stress mark inside a word) and the layout word «Вместе» is a remark. "
          "The English is Julius West’s translation (Project Gutenberg #7986, first published 1912), aligned speech by speech to the Russian; the translator’s own notes are moved to the glossary.")
SRC_RU = ("Текст из русской Викитеки (по Полному собранию сочинений А. П. Чехова, т. 13, М., 1978, через feb-web.ru); исправлены лишь явные ошибки разметки "
          "(одна лишняя скобка, одна ремарка без разметки, один знак ударения внутри слова), слово «Вместе» из таблицы стало ремаркой. "
          "Английский перевод Джулиуса Уэста (Project Gutenberg № 7986, 1912), сверенный с русским текстом реплика за репликой.")

B = {
    "slug": "three-sisters", "prefix": "Three_Sisters", "lang": "en", "title": "Three Sisters", "author": "Anton Chekhov", "author_ru": "Антон Чехов", "year": 1901, "title_original": "Три сестры",
    "publication_note": "written in 1900, first published in 1901 in the magazine «Русская мысль»; first staged by the Moscow Art Theatre on 31 January 1901",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "translation": {"translator": "Julius West", "year": 1912, "source": "Project Gutenberg", "gutenberg_id": 7986,
                    "title": "Plays by Anton Chekhov, Second Series", "rights": "public domain in the United States (the translator died in 1918; Project Gutenberg gives the text without restrictions)",
                    "credit": "English translation by Julius West (Plays by Anton Chekhov, Second Series, 1912), from Project Gutenberg #7986."},
    "translation_credit": "English translation by Julius West, from «Plays by Anton Chekhov, Second Series» (1912), Project Gutenberg #7986. Public domain.",
    "text_note": "A play: the names before the speeches are the speakers, the stage directions are set in italics. Where Julius West’s translation leaves out a speech or a direction of the Russian, the English has nothing at that place.",
    "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": FIGS, "art_alt": ALT,
    "glossary": gl, "thumb_art": "01_name_day", "thumb_position": "50% 50%", "thumb_sub": "A DRAMA IN FOUR ACTS", "cover_bg": ["#1c2c4c", "#e8a878"],
    "summary": "Three sisters in a provincial garrison town dream of going back to Moscow while life passes them by. Chekhov’s drama of 1901, complete, in Julius West’s English translation.",
    "site_description": "On Irina’s name-day, a year after their father’s death, Olga, Masha and Irina Prosorov dream of returning to Moscow, where they grew up. The new battery commander Vershinin comes to the house, the old doctor Chebutikin gives a silver samovar, and their brother Andrey proposes to Natasha, who in time takes over the house and the family. Years pass, a fire burns through the town, love comes to Masha, and when the brigade leaves the sisters are left with the one thing Chekhov lets them hold on to: to go on living and working. Four acts, complete; English translation by Julius West, with the Russian original alongside.",
    "tags": ["Chekhov", "Anton Chekhov", "Three Sisters", "Tri sestry", "play", "drama", "Russian literature", "classic literature", "theatre", "public domain", "Julius West"],
    "hashtags": "#Chekhov #ThreeSisters #classicliterature #russianliterature #play #publicdomain",
    "episodes": [{"title": t, "from_part": a, "to_part": b, "thumb_art": art, "blurb": bl, "title_ru": tr, "blurb_ru": blr} for a, b, art, t, tr, bl, blr in EP],
    "ru": {
        "title": "Три сестры", "author": "Антон Чехов", "names": dict(zip(K, RU)),
        "note": "Драма в четырёх действиях, 1901. Издание для чтения с оригинальными иллюстрациями; имена перед репликами — говорящие, ремарки набраны курсивом.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия действий (после слов «Действие первое» и т. д.) и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "В день именин Ирины, через год после смерти отца, Ольга, Маша и Ирина Прозоровы мечтают вернуться в Москву, где выросли. В доме появляется новый батарейный командир Вершинин, старый доктор Чебутыкин дарит серебряный самовар, а брат Андрей делает предложение Наташе, которая со временем становится хозяйкой всего. Идут годы, в городе горит пожар, Маша находит любовь, и когда бригада уходит, сёстрам остаётся то, что Чехов оставляет им: жить и работать. Драма Чехова «Три сестры», четыре действия.",
        "thumb_sub": "ДРАМА В ЧЕТЫРЁХ ДЕЙСТВИЯХ", "hashtags": "#Чехов #ТриСестры #русскаяклассика #пьеса #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Три сестры", "пьеса", "драма", "русская классика", "школьная программа", "читать пьесу"]},
}
assert set(B["art"].values()) <= set(NAMES) and {f["art"] for f in FIGS} <= set(NAMES) and set(ALT) == set(NAMES), set(NAMES) ^ set(ALT)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(NAMES), "pictures,", len(FIGS), "figures,", len(gl), "glossary entries")

#!/usr/bin/env python3
"""Writes book.json (the reading edition: text, pictures, credits; no video/voice settings yet)."""
import json
from make_art import NAMES

S = json.load(open("source_clean.json"))
PARTS = [x["part"] for x in S]
OF = {"1": ("Part One", "Часть первая"), "2": ("Part Two", "Часть вторая")}
names = {p: OF[p[0]][0] for p in PARTS}
names_ru = {p: OF[p[0]][1] for p in PARTS}

ART = {"1.I": "01_settlement_dawn", "1.IV": "02_kitchen_lamp", "1.V": "03_khokhol_arrives", "1.VII": "04_evening_songs", "1.X": "05_night_search", "1.XII": "06_factory_crowd",
       "1.XIV": "07_gate_pots", "1.XXVII": "08_may_day", "1.XXVIII": "09_soldiers_square", "2.II": "10_nikolay_piano", "2.IV": "11_pilgrims_road", "2.V": "12_tar_works",
       "2.XII": "13_egors_funeral", "2.XV": "14_village_fair", "2.XVII": "15_village_hut", "2.XXIV": "16_courtroom", "2.XXIX": "17_mother_with_bag"}
FIGS = [{"part": "2.XXIX", "after": 30, "art": "18_station_crowd", "caption": "At the station", "caption_ru": "На вокзале"}]

ALT = {
    "01_settlement_dawn": "Dawn over the workers’ suburb: the factory with lit windows and smoking chimneys, a group of grim workers going to the shift, and a grey-haired woman in a dark scarf",
    "02_kitchen_lamp": "A small kitchen in the evening: Pavel reads at the table under the lamp while his mother watches him from the side",
    "03_khokhol_arrives": "In the lamplit room Pavel, his mother and the tall fair-haired Little Russian, Andrey, with a moustache, meeting",
    "04_evening_songs": "The Saturday evening gathering: friends round the samovar, Andrey and a fair young woman among them, Pavel and his mother listening",
    "05_night_search": "The night search: two gendarmes in dark coats beside a pile of books on the floor, Pavel and his mother standing calmly aside",
    "06_factory_crowd": "A crowd of workers in the factory yard, Pavel in front speaking, the grey factory and smoking chimneys behind",
    "07_gate_pots": "At the factory gate the mother, carrying two large pots of food, is stopped by a gendarme while workers watch",
    "08_may_day": "The May Day procession: Pavel carries a red banner at the head of a crowd of workers, his mother walking beside him",
    "09_soldiers_square": "A line of soldiers with bayonets closes the street; Pavel with the red banner and his mother stand facing them",
    "10_nikolay_piano": "In Nikolay’s flat: Nikolay at the piano, Sofya in a plum dress and the mother, listening",
    "11_pilgrims_road": "On a country road the mother and Sofya, dressed as poor pilgrims with sticks and bundles, walk towards a village",
    "12_tar_works": "The tar-burners’ clearing in the forest: a hut, the smoking tar-pit, two workers and the mother resting",
    "13_egors_funeral": "A cemetery under a grey sky: a coffin, mourners in black and a red banner raised over the grave of Yegor",
    "14_village_fair": "A village square on a fair day: the black-bearded peasant Rybin speaks, his fist raised, to the crowd of villagers",
    "15_village_hut": "Inside a peasant’s hut the mother sits at the table by the samovar with a bearded peasant, a woman standing by the stove",
    "16_courtroom": "The courtroom: three judges at the bench, soldiers guarding the dock, Pavel and Andrey standing, the mother seated at the side",
    "17_mother_with_bag": "The mother walks alone through the dark street with a heavy bag of leaflets set down beside her",
    "18_station_crowd": "The railway station: the mother with her bag in a crowd, two gendarmes closing in, a lamp-lit platform behind",
}
assert set(ALT) == set(NAMES) and set(ART.values()) | {f["art"] for f in FIGS} == set(NAMES)

N_FIX = 43
SRC_EN = ("Russian text from ru.wikisource.org («Мать», after M. Gorky, Collected Works, vol. 8, Moscow: Nauka, 1970: the second, 1907 version), compared word by word with az.lib.ru; "
          f"{N_FIX} obvious scan errors were corrected and 24 stray marks removed. English text: the anonymous translation published by D. Appleton and Company, New York, 1907 "
          "(first printed in Appleton’s Magazine, 1906), from Project Gutenberg, ebook #3783; the translator is not named. It was made from Gorky’s first version, so it "
          "differs from the 1907 Russian text here (some passages are extra, some are left out); its paragraphs are placed under the Russian chapters, which the author numbered "
          "only (no chapter titles).")
SRC_RU = ("Русский текст: ru.wikisource.org («Мать», по изданию: М. Горький. Полное собрание сочинений. Художественные произведения. Т. 8. М.: Наука, 1970; "
          f"вторая редакция 1907 года), сверен по словам с az.lib.ru; исправлено {N_FIX} очевидных ошибок распознавания и убрано 24 лишних знака. Главы названы так, как у автора: только номера.")

B = {
    "slug": "mother", "prefix": "Mother", "lang": "en",
    "title": "Mother", "author": "Maxim Gorky", "author_ru": "Максим Горький", "year": 1907, "title_original": "Мать",
    "publication_note": "written in 1906 in the United States and on Capri; the English version appeared in Appleton’s Magazine in 1906 and as a book in New York in 1907, the Russian book (second version) in 1907",
    "source_note": SRC_EN,
    "translated_from": "the Russian (Gorky’s first version, 1906)",
    "translation_credit": {"translator": "anonymous (no translator is named in the Appleton edition or the Project Gutenberg file)", "publisher": "D. Appleton and Company, New York",
                           "year": 1907, "gutenberg_id": 3783, "licence": "public domain in the United States (Gutenberg: “Public domain in the USA”); the author died in 1936"},
    "parts": PARTS, "names": names, "art": ART, "art_alt": ALT, "figures": FIGS,
    "glossary": [
        ["Pelageya Nilovna (Nilovna)", "the mother’s name. Nilovna is her patronymic (“daughter of Nil”): friends and comrades call her Nilovna, a respectful way of addressing a woman. The translation writes her first name as Pelagueya."],
        ["Little Russian", "an old name for a Ukrainian. Andrey, Pavel’s friend, is one; in Russian he is also called “Khokhol” (from the topknot of Cossack-style hair), half teasing, half friendly."],
        ["Pasha, Pavlusha, Andryusha", "affectionate forms of Pavel and Andrey; Russian names are shortened with endings that show tenderness."],
        ["the workers’ suburb (slobodka)", "a settlement of small wooden houses around the factory, with its own tavern and its own rules; most of its people live and die within sight of the works."],
        ["comrade", "the word the young socialists use for each other; in the book it also means a fellow worker or friend of the cause."],
        ["Social Democrats, Socialists", "members of the revolutionary parties of 1900-1905, who spread forbidden newspapers and leaflets among the workers; to the police they were “politicals”."],
        ["leaflet (proclamation)", "a forbidden printed sheet, usually of one page, handed out in secret at factories; the mother ends by carrying them herself."],
        ["gendarme", "a policeman of the political police, in dark blue; gendarmes searched houses by night and arrested people without a trial."],
        ["pirog (pl. pirogs)", "a baked pie with a filling, the usual holiday food."],
        ["samovar", "a metal urn with a tap and a chimney, heated with charcoal, for making tea; the centre of every evening at home."],
        ["kopeck, rouble", "the small coin and the main unit of money; a rouble is a hundred kopecks. The “marsh kopeck” of the story is a deduction from the workers’ pay for draining the marsh behind the factory."],
        ["verst", "an old Russian measure of distance, a little more than a kilometre (about two thirds of a mile)."],
        ["pood", "an old measure of weight, about 16 kilograms (36 pounds)."],
        ["May Day", "1 May, the workers’ holiday; in the Russia of the book it was forbidden to celebrate it openly, and the procession in Part One is a protest."],
    ],
    "thumb_art": "08_may_day", "thumb_position": "50% 55%", "thumb_sub": "A NOVEL<br>READING EDITION",
    "cover_bg": ["#2a0c10", "#0e0608"],
    "summary": "A factory widow, grey-haired and afraid of everything, watches her son Pavel change: he reads forbidden books and brings home friends who talk of a different life. Little by little she follows him, and finds a courage she never knew she had.",
    "site_description": "In a smoky workers’ suburb the whole life of the people is decided by the factory whistle: work, drink, fights and early death. Pelageya Nilovna Vlasova, a widow beaten by her husband for twenty years, is frightened when her son Pavel begins to read forbidden books and to bring home his friends: Andrey the Little Russian, Natasha, Sasha, Rybin and others. First she only feeds them; then she begins to listen; after the May Day procession and Pavel’s arrest she carries leaflets into the factory and through the villages, and at last she stands up for her son’s words herself. Gorky’s novel of 1906-1907, the first great book of socialist realism, is told through the mother’s eyes: it is a story about fear that turns into faith. Reading edition with illustrations. The English is the anonymous Appleton translation of 1907, arranged under the chapters of the Russian text.",
    "tags": ["Gorky", "Maxim Gorky", "Mother", "Mat", "Russian literature", "classic literature", "novel", "1905 revolution", "public domain", "reading edition", "English translation"],
    "hashtags": "#Gorky #Mother #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Мать", "author": "Максим Горький", "names": names_ru,
        "note": "Роман 1906–1907 годов. Издание для чтения с иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "В дымной рабочей слободке жизнь людей решает фабричный гудок: работа, водка, драки и ранняя смерть. Пелагея Ниловна Власова, двадцать лет битая мужем вдова, с тревогой смотрит, как сын Павел читает запрещённые книги и приводит в дом друзей: хохла Андрея, Наташу, Сашу, Рыбина и других. Сначала она только кормит их, потом начинает слушать; после первомайской демонстрации и ареста Павла она носит листовки на фабрику и по деревням, а в конце сама встаёт на защиту сыновнего слова. Роман Горького, написанный в 1906 году, рассказан глазами матери: это история о том, как страх превращается в веру.",
        "thumb_sub": "РОМАН<br>ЧТЕНИЕ",
        "hashtags": "#Горький #Мать #русскаяклассика #общественноедостояние",
        "tags": ["Горький", "Максим Горький", "Мать", "русская классика", "роман", "читать онлайн", "революция 1905 года"],
    },
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(PARTS), "parts,", len(ART), "part pictures,", len(FIGS), "figures")

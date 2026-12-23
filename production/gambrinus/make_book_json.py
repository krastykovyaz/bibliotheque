#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
EN = ["The Cellar", "The Port", "Sashka Plays", "The Guests", "Called Up", "The Return", "Days of Freedom", "No Anthems", "The Ocarina"]
RU = ["Подвал", "Порт", "Сашка играет", "Гости «Гамбринуса»", "Призыв", "Возвращение", "Дни свободы", "Никаких гимнов", "Окарина"]
ART = ["02_king", "05_port", "09_evening_hall", "12_fishermen", "17_called_up", "22_return", "23_freedom", "29_ten_men", "33_ocarina"]
ALT = {
    "01_street_door": "A lit doorway with stone steps leading down from an evening street in a port town",
    "02_king": "A large painted relief of King Gambrinus with crown and ermine, raising a foaming tankard in a vaulted cellar",
    "03_murals": "Wall paintings in a beer cellar: German huntsmen, frogs playing music, and marquises by a swan pond",
    "04_stage": "A bald violinist with a little white dog playing on a small platform beside a piano, drinkers at barrel tables",
    "05_port": "A busy harbour with sailing ships, a steamer, a lighthouse and porters carrying bales",
    "06_city_lights": "Three men on a dark quay looking up at the lights of the city on the hill",
    "07_lanes": "A steep narrow street at night with lit shutters, a tavern sign and passing sailors",
    "08_afternoon": "The violinist playing alone in the quiet cellar in the afternoon while the woman at the counter listens",
    "09_evening_hall": "The beer cellar packed in the evening, barrels covered with mugs and bottles, the violinist on his platform",
    "10_serenade": "The violinist with a mug among cheering guests who raise their glasses to him",
    "10b_many_nations": "Sailors and fishermen of many nations singing round the piano",
    "11_winter_sea": "Three fishermen rowing a longboat through a winter storm",
    "12_fishermen": "Huge fishermen in sea boots drinking in the cellar while the violinist plays",
    "13_english": "English sailors standing arm in arm and singing as the violinist plays for them",
    "14_jig": "Two sailors dancing a jig in a ring of clapping comrades",
    "15_lezginka": "A Georgian dancer in a tall cap on tiptoe among clapping friends",
    "16_war_news": "Guests reading newspapers at the barrel tables",
    "17_called_up": "The violinist standing at the counter with a call-up paper, the woman behind it and the little dog",
    "18_farewell": "The violinist holding his little dog while the woman raises her hand to bless him",
    "19_empty_hall": "An almost empty cellar; a hired comedian in checks is pelted on the platform",
    "20_newspaper": "The woman at the counter reading a newspaper by gaslight, the little white dog beside her",
    "21_manchuria": "A flute player in uniform ahead of a column of soldiers among the hills at sunset",
    "22_return": "The guests tossing the returned violinist up towards the vault",
    "23_freedom": "A joyful crowd in the street with red flags and flying leaflets",
    "24_officer": "A short, red-faced police officer shaking his finger in the cellar before the violinist",
    "25_dark_city": "Boarded shop windows, a patrol with rifles and a gun in a gateway on a dark street",
    "26_pogrom_street": "An empty street with broken windows, a hanging shutter and drifting feathers under a red sky",
    "27_by_the_wall": "The violinist and his little dog against a wall while the shadows of a crowd pass",
    "28_night_signs": "Men in tall sheepskin caps outside the lit signs of night taverns",
    "29_ten_men": "Men in sheepskin caps at the tables and their red-haired leader facing the violinist",
    "30_violin_neck": "The violinist holding high the neck of his broken violin as the pieces fly",
    "31_night_street": "At night outside the cellar, dark figures close in on the violinist under a street lamp",
    "32_bearded": "A pale bearded violinist coming down the steps one spring evening as the guests rise",
    "33_ocarina": "The violinist, one arm crooked to his side, playing an ocarina",
    "34_dance": "The whole cellar dancing to the little ocarina under the figure of King Gambrinus",
}
FIGURES = [("III", 6, "08_afternoon", "From the strings of Sashka's violin wept a sorrow as old as the earth.", "Со струн Сашкиной скрипки плакала древняя, как земля, скорбь."),
           ("III", 22, "10_serenade", "From every table mugs of beer were sent to him.", "Со всех столов ему присылали кружки с пивом."),
           ("IV", 14, "14_jig", "The Englishmen sprang up and cleared a space for the jig.", "Англичане вскакивали и расчищали место."),
           ("VI", 20, "21_manchuria", "He was enrolled in the band to play the flute.", "Его зачислили в музыкантскую команду играть на флейте.")]
FX = {**{a: "flicker" for a in ("02_king", "03_murals", "04_stage", "08_afternoon", "09_evening_hall", "10_serenade", "10b_many_nations", "12_fishermen",
                                "13_english", "14_jig", "15_lezginka", "16_war_news", "17_called_up", "18_farewell", "19_empty_hall", "20_newspaper",
                                "22_return", "24_officer", "29_ten_men", "32_bearded", "33_ocarina", "34_dance")}, "11_winter_sea": "snow"}

SRC_EN = ("Russian text from ilibrary.ru, after A. I. Kuprin, Collected Works in six volumes, vol. 4 (Moscow, 1958), compared with the copy at ru.wikisource.org; "
          "a few evident misprints are corrected. The author numbers the nine chapters; the chapter titles were made for this edition.")
SRC_RU = ("Текст с ilibrary.ru, по изданию: А. И. Куприн. Собрание сочинений в 6 томах. Т. 4. М.: Гослитиздат, 1958; сверен с копией в русской Викитеке, "
          "исправлено несколько явных опечаток. Главы пронумерованы автором, их названия сделаны для этого издания. «Rule Britannia» — «Правь, Британия» (англ.).")

FOCUS = {'01_street_door': [[0.5, 0.7], [0.65, 0.75], [0.2, 0.55]], '02_king': [[0.49, 0.35], [0.65, 0.3], [0.15, 0.65]], '03_murals': [[0.18, 0.45], [0.5, 0.45], [0.82, 0.45]], '04_stage': [[0.63, 0.62], [0.18, 0.75], [0.8, 0.6]], '05_port': [[0.25, 0.5], [0.45, 0.65], [0.85, 0.55]], '06_city_lights': [[0.45, 0.35], [0.24, 0.7], [0.75, 0.6]], '07_lanes': [[0.24, 0.7], [0.65, 0.75], [0.8, 0.35]], '08_afternoon': [[0.3, 0.6], [0.85, 0.55], [0.5, 0.6]], '09_evening_hall': [[0.7, 0.45], [0.2, 0.75], [0.55, 0.75]], '10_serenade': [[0.5, 0.5], [0.22, 0.7], [0.75, 0.7]], '10b_many_nations': [[0.46, 0.65], [0.22, 0.65], [0.76, 0.7]], '11_winter_sea': [[0.5, 0.6], [0.3, 0.3], [0.7, 0.75]], '12_fishermen': [[0.25, 0.65], [0.72, 0.6], [0.48, 0.75]], '13_english': [[0.25, 0.65], [0.68, 0.6], [0.9, 0.5]], '14_jig': [[0.46, 0.65], [0.82, 0.45], [0.15, 0.7]], '15_lezginka': [[0.42, 0.55], [0.73, 0.55], [0.17, 0.7]], '16_war_news': [[0.49, 0.62], [0.28, 0.65], [0.72, 0.65]], '17_called_up': [[0.4, 0.55], [0.76, 0.45], [0.68, 0.62]], '18_farewell': [[0.42, 0.55], [0.58, 0.55], [0.78, 0.55]], '19_empty_hall': [[0.54, 0.65], [0.25, 0.75], [0.75, 0.7]], '20_newspaper': [[0.52, 0.45], [0.66, 0.65], [0.78, 0.35]], '21_manchuria': [[0.7, 0.55], [0.22, 0.65], [0.6, 0.4]], '22_return': [[0.5, 0.35], [0.3, 0.65], [0.72, 0.65]], '23_freedom': [[0.5, 0.7], [0.25, 0.6], [0.75, 0.35]], '24_officer': [[0.45, 0.6], [0.71, 0.5], [0.14, 0.7]], '25_dark_city': [[0.48, 0.72], [0.18, 0.5], [0.86, 0.65]], '26_pogrom_street': [[0.5, 0.6], [0.25, 0.4], [0.55, 0.85]], '27_by_the_wall': [[0.52, 0.7], [0.2, 0.55], [0.82, 0.55]], '28_night_signs': [[0.2, 0.5], [0.48, 0.7], [0.78, 0.5]], '29_ten_men': [[0.5, 0.68], [0.7, 0.55], [0.17, 0.7]], '30_violin_neck': [[0.48, 0.35], [0.78, 0.7], [0.18, 0.75]], '31_night_street': [[0.5, 0.65], [0.3, 0.7], [0.75, 0.65]], '32_bearded': [[0.23, 0.55], [0.65, 0.7], [0.85, 0.7]], '33_ocarina': [[0.5, 0.4], [0.68, 0.3], [0.25, 0.65]], '34_dance': [[0.5, 0.4], [0.28, 0.75], [0.7, 0.6]]}

scenes = json.load(open("scenes.json"))
B = {
    "slug": "gambrinus",
    "prefix": "Gambrinus",
    "lang": "en",
    "title": "Gambrinus",
    "author": "Alexander Kuprin",
    "author_ru": "Александр Куприн",
    "year": 1907,
    "title_original": "Гамбринус",
    "publication_note": "first published in 1907 in the journal «Современный мир»",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "scenes": scenes,
    "art_alt": ALT,
    "figures": [{"part": p, "after": n, "art": a, "caption": en, "caption_ru": ru} for p, n, a, en, ru in FIGURES],
    "fx": FX,
    "focus": FOCUS,
    "glossary": [
        ["Gambrinus", "a legendary Flemish or German king, the patron of beer and brewers."],
        ["Sashka, Sasha", "familiar forms of the name Alexander."],
        ["Belochka, Belinka", "the dog's name: “little white one”."],
        ["verst, pood", "about 1.07 kilometres; about 16 kilograms."],
        ["vershok", "about 4.4 centimetres; here, the height that made a man fit for service."],
        ["“Hoist away!”", "the sailors' call «vira», the order to haul upwards."],
        ["Volunteer Fleet", "a state-backed Russian shipping line."],
        ["Franco-Russian celebrations", "the festivities for the alliance with France in the 1890s."],
        ["war with Japan", "the Russo-Japanese War of 1904–1905; Kuropatkin commanded the Russian army."],
        ["Wafangou", "a battle in southern Manchuria, June 1904."],
        ["“Pindoses”", "a mocking local nickname for the Greeks of the Black Sea coast."],
        ["freedom", "the October days of 1905, after the Tsar's manifesto granting civil liberties."],
        ["pogrom", "organised mob violence against Jews."],
        ["Browning", "a make of pistol."],
        ["St George ribbons", "orange and black ribbons of a military order, worn here by monarchist gangs."],
        ["Yid", "an insulting word for a Jew; it renders the Russian slur."],
        ["ocarina", "a small egg-shaped wind instrument of clay."]],
    "thumb_art": "04_stage",
    "thumb_position": "50% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#141a34", "#1d100c"],
    "summary": "In a beer cellar of a great southern port the Jewish fiddler Sashka plays every night for sailors, fishermen and thieves. War, revolution and pogrom pass over him, and still he finds a way to make music.",
    "site_description": "Gambrinus is a beer cellar in a southern Russian port, and its soul is Sashka, a little Jewish fiddler with a white dog on his knees, who can play any song a sailor from any country asks for. Then come the war with Japan, the bright days of 1905, the pogrom and the men who demand the anthem. Kuprin's story of 1907 is warm, noisy and unflinching, and ends with one of the most famous affirmations of art in Russian literature. A story for adult readers: it contains anti-Jewish slurs and violence of the pogrom time, the killing of a dog, drunkenness and brutality.",
    "tags": ["Kuprin", "Alexander Kuprin", "Gambrinus", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Kuprin #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Гамбринус",
        "author": "Александр Куприн",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1907 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "«Гамбринус» — пивная в подвале большого южного порта, а её душа — Сашка, маленький еврей-скрипач с белой собачкой на коленях, который сыграет любую песню матросу из любой страны. Потом приходят японская война, светлые дни 1905 года, погром и люди, требующие гимна. Рассказ Куприна 1907 года — тёплый, шумный и беспощадный, а кончается одним из самых известных в русской литературе слов о силе искусства. Для взрослых читателей: в нём оскорбительные слова о евреях, насилие времени погромов, гибель собаки, пьянство и жестокость.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Куприн #аудиокнига #русскаяклассика #гамбринус #общественноедостояние",
        "tags": ["Куприн", "Александр Куприн", "Гамбринус", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) and set(ART) <= used and set(FX) <= used and set(FOCUS) == used and {f[2] for f in FIGURES} <= used, (used ^ set(PICTURES), used ^ set(ALT))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")

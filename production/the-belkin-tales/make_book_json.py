#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI"]
EN = ["From the Publisher", "The Shot", "The Blizzard", "The Undertaker", "The Stationmaster", "The Young Lady Turned Peasant"]
RU = ["От издателя", "Выстрел", "Метель", "Гробовщик", "Станционный смотритель", "Барышня-крестьянка"]

ALT = {
    "02_neighbour_letter": "The old neighbour in a bottle-green coat writing his letter at a desk by candlelight, a tiled stove and a bookcase behind him",
    "03_ledgers_snoring": "At a round table the neighbour and the bailiff talk over account books while young Belkin dozes in a chair, little z's rising",
    "04_manuscripts_windows": "A snowy estate house with its windows papered over with Belkin's manuscripts; the old housekeeper stands in the snow",
    "05_silvio_wall": "Silvio in a black coat beside a table of pistols, the plank wall behind him pitted with hundreds of bullet holes",
    "06_faro_candlestick": "Officers around a faro table; Silvio deals while a young hussar flings a heavy candlestick",
    "07_ace_on_the_gate": "Silvio aims at a playing card pinned to a gate while three officers look on in a summer field",
    "08_post_day": "Officers lined along a long table on post day, Silvio reading a letter in the glow of a window",
    "09_night_pipes": "Silvio and the young officer smoking pipes by a lamp in a bullet-scarred room",
    "10_ball_slap": "In a ballroom the young hussar in red slaps Silvio's cheek, the ladies gathered at the side",
    "11_cherries_duel": "A dawn duel: Silvio's opponent in white eats cherries from his cap while Silvio holds the pistol, seconds beside them",
    "12_lonely_estate": "The officer and his old housekeeper at the lamplit table of a lonely country house in the rain",
    "13_count_study": "The Count and Countess in the study, a bullet-struck picture on the wall and the officer arriving",
    "14_fly_on_the_wall": "The officer raises a pistol toward a fly on the wall of the study while the Count and Countess sit on the sofa",
    "15_night_duel": "Night: Silvio with his pistol drawn faces the Count beside the bullet-struck picture, a candle between them",
    "16_masha_rushes_in": "The Countess in white rushes through the open door as Silvio and the Count stand with pistols",
    "17_chapel_sleigh": "A sleigh with two horses crosses a snowy field at night toward a small chapel",
    "18_lovers_chapel": "At dusk by a snowy chapel Masha in white and Vladimir in green plan their flight",
    "19_masha_letters": "Masha at her desk by candlelight with letters and a trunk, snow falling outside the window",
    "20_garden_flight": "At night Masha and her maid leave the manor garden toward a waiting sleigh, snow falling",
    "21_lost_in_the_field": "Vladimir alone in a sleigh in an endless white blizzard, a dark shape on the horizon",
    "22_village_window": "A moonlit village hut; an old man looks out of the window and Vladimir stands in the snow beside his horse",
    "23_masha_fever": "Masha ill in bed by candlelight, her mother and the doctor at her side",
    "24_regiments_return": "Hussars ride home along a road under a bright sky, women waving, an old man cheering",
    "25_burmin_hussar": "The drawing room: Burmin in his red dolman talks with Masha beside her mother at the card table",
    "26_pond_willow": "By a pond under a willow Burmin in red and Masha in white speak, the hills green behind them",
    "27_night_church_light": "A snowy night, a lit church and a sleigh with horses drawn up beside it",
    "28_church_wedding": "Inside the candlelit church the old priest with Burmin and Masha, the witnesses and the maid",
    "29_hearse_new_house": "A cart of coffins and two horses beside the yellow house the undertaker has just moved into",
    "30_schultz_visit": "The undertaker at tea with the German shoemaker Schultz beside a samovar, boots stacked at the side",
    "31_german_party": "A long table of German craftsmen and their wives raising mugs of beer at the silver wedding",
    "32_undertaker_drunk": "The undertaker home drunk, his maid scolding him, coffins standing against the wall by candlelight",
    "33_tryukhina_wake": "Mourners with candles by Tryukhina's coffin laid on a table, the undertaker among them",
    "34_gate_at_night": "A moonlit night: a figure in a cocked hat at the undertaker's gate, a watchman with a halberd to the side",
    "35_guests_of_the_dead": "A dim hall where the dead stand around the undertaker, a skeleton among them",
    "36_morning_aksinya": "Morning: the undertaker waking in bed, his maid at a samovar and his daughters standing by",
    "37_post_station_bell": "A rainy post station: the stationmaster in green and a traveller; a coach and horses wait outside",
    "38_general_courier": "A road in front of the post house: a general's coach waiting, the stationmaster looking on, a traveller shouting",
    "39_prodigal_son_pictures": "Inside the post house hung with pictures: the stationmaster, his daughter Dunya in blue and a traveller",
    "39b_dunya_tea": "Dunya pours tea from the samovar between the stationmaster and the traveller",
    "40_samson_old": "The same post house years later, shabby and cold: a traveller stands by the empty bed",
    "41_hussar_arrives": "A snowy night: the hussar arrives at the post house as Dunya turns and her father sits at the candle",
    "42_dunya_nursing": "Dunya at the bedside of the hussar lying ill, the stationmaster and the doctor behind her",
    "42b_empty_church": "A plain church: the stationmaster standing alone while a priest and two women pray",
    "43_minsky_study": "In his Petersburg study the hussar Minsky faces the old stationmaster over a desk",
    "44_dunya_room": "Dunya in a pink gown on the hussar's knee in a rose-coloured room, her father at the door",
    "45_samson_punch": "The old stationmaster drinks punch by candlelight with a visitor in the shabby post house",
    "46_autumn_village": "An autumn village: a traveller and a lady in a long dress outside the post house under golden trees",
    "47_graveyard": "A village graveyard: a traveller beside the old stationmaster's grave and a red-haired boy",
    "48_two_estates": "Two neighbouring estates: old Berestov in a fur-trimmed coat on one side and Muromsky in a blue coat on the other",
    "49_alexey_hunter": "Young Alexey on horseback among autumn birches, his hounds running below",
    "50_young_ladies": "In Liza's room Liza in white, her maid Nastya and the governess Miss Jackson",
    "51_nastya_tells": "Nastya excitedly tells Liza about the young master as she sits in her room",
    "52_sarafan_sewing": "Peasant girls sewing a sarafan while Liza in blue stands before a mirror",
    "53_dawn_run": "At sunrise Liza in a blue peasant dress runs across the fields, a herd in the distance",
    "54_grove_meeting": "In a sunlit birch grove Alexey and Liza in peasant blue meet, a dog at their feet",
    "55_akulina_promise": "In the grove Alexey and Liza as the peasant girl Akulina, he pleading, she promising",
    "56_breakfast_jackson": "Breakfast at Muromsky's: Muromsky and Liza at the table and Miss Jackson standing by",
    "57_second_meeting": "Alexey and Akulina meet again on the grove path",
    "58_happy_lovers": "Alexey and Liza together in the grove path, flowers in the grass and light falling through the trees",
    "59_muromsky_falls": "Muromsky thrown from his horse on a country road while Berestov looks on and two boys run up",
    "60_muromsky_limping": "Muromsky limping to his portico on Liza's arm as the neighbour's horse waits",
    "61_liza_whitened": "Liza in a pink gown with whitened face; the two squires, Alexey, Muromsky and Miss Jackson around her",
    "61b_french_dinner": "A dinner table where Berestov, Alexey, Liza, Muromsky and Miss Jackson sit",
    "62_reading_lesson": "Alexey teaches Akulina to read in the grove, a book between them and a dog at their feet",
    "63_oak_post_office": "Alexey and Nastya at the hollow oak that serves as their post office",
    "64_berestov_ultimatum": "Old Berestov at his desk delivering his ultimatum to Alexey standing before him",
    "65_alexey_writes": "Alexey writes a letter at his desk by candlelight, rain on the window, a letter on the floor and his dog beside him",
}
FOCUS = {n: [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]] for n in ALT}
FX = {n: "snow" for n in ("17_chapel_sleigh", "18_lovers_chapel", "19_masha_letters", "20_garden_flight", "21_lost_in_the_field", "22_village_window", "27_night_church_light", "41_hussar_arrives")}
FX.update({n: "flicker" for n in ("02_neighbour_letter", "06_faro_candlestick", "09_night_pipes", "15_night_duel", "23_masha_fever", "28_church_wedding", "32_undertaker_drunk", "33_tryukhina_wake", "45_samson_punch", "65_alexey_writes", "64_berestov_ultimatum")})
FX.update({n: "rain" for n in ("12_lonely_estate", "37_post_station_bell")})

SRC_EN = ("Russian text from ru.wikisource.org, compared with az.lib.ru; a few plain scan errors were corrected and the edition's older spelling was kept. "
          "Pushkin's epigraphs and notes are kept. The English translation was made for this edition from the Russian, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки, сверенный с az.lib.ru; исправлено несколько явных ошибок распознавания, старое написание сохранено. "
          "Эпиграфы и примечания Пушкина сохранены. Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("The_Belkin_Tales_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


B = {
    "slug": "the-belkin-tales",
    "prefix": "The_Belkin_Tales",
    "lang": "en",
    "title": "The Belkin Tales",
    "author": "Alexander Pushkin",
    "author_ru": "Александр Пушкин",
    "year": 1831,
    "title_original": "Повести покойного Ивана Петровича Белкина",
    "publication_note": "written in the Boldino autumn of 1830 and published in 1831 under the invented name of the late Ivan Petrovich Belkin",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "03_ledgers_snoring", "II": "05_silvio_wall", "III": "18_lovers_chapel", "IV": "29_hearse_new_house", "V": "37_post_station_bell", "VI": "54_grove_meeting"},
    "figures": [fig("11_cherries_duel", "The duel with the cherries", "Дуэль с черешнями"), fig("21_lost_in_the_field", "Lost in the blizzard", "Заблудившись в метели"),
                fig("28_church_wedding", "The wedding in the church", "Венчание в церкви"), fig("35_guests_of_the_dead", "The guests of the dead", "Гости мертвецов"),
                fig("39_prodigal_son_pictures", "The pictures of the prodigal son", "Картинки о блудном сыне"), fig("47_graveyard", "The stationmaster's grave", "Могила смотрителя"),
                fig("53_dawn_run", "A run at dawn", "Бег на заре"), fig("63_oak_post_office", "The hollow oak", "Дупло дуба")],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["Belkin", "Ivan Petrovich Belkin, the invented author: a modest country squire. Pushkin presents himself only as the publisher of his papers."],
        ["epigraph", "a short quotation set before a tale; Pushkin gives one to each of the tales and, to the first, a line from Fonvizin's comedy The Minor."],
        ["hussar", "a light-cavalry officer in a braided jacket; the type of the dashing young officer."],
        ["faro", "a card game of chance, popular among officers and the root of many quarrels."],
        ["duel", "a fight with pistols between gentlemen; an insult could be answered only this way."],
        ["rank (chin)", "Russia's Table of Ranks: the stationmaster is a fourteenth-class clerk, the lowest, and every traveller outranks him."],
        ["post station", "a house on the main road where travellers changed horses; the stationmaster kept the horses and the register."],
        ["prodigal son", "the Bible parable; the pictures of it on the wall of the post house foretell the tale."],
        ["sarafan", "a long sleeveless peasant dress, worn over a blouse."],
        ["versta", "an old Russian measure of distance, about a kilometre."],
        ["Anglomaniac", "a person mad for everything English, like Muromsky."]],
    "thumb_art": "11_cherries_duel",
    "thumb_position": "40% 50%",
    "thumb_sub": "FIVE TALES<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#1c2444", "#6a7a9a"],
    "summary": "Five short tales by the invented Ivan Belkin: a duel postponed for years, a runaway wedding and a blizzard, an undertaker's nightmare, a stationmaster's lost daughter and a young lady who pretends to be a peasant.",
    "site_description": "In his Boldino autumn of 1830 Pushkin put five tales together and signed them with the name of an invented, modest country squire, the late Ivan Petrovich Belkin. A duellist who will not fire his shot; a girl who marries a stranger in a blizzard; an undertaker who invites the dead to his house-warming; a poor stationmaster who loses his daughter to a passing hussar; a landowner's daughter who dresses as a peasant to meet the neighbour's son. Light, perfect and humane, the cycle launched Russian prose.",
    "tags": ["Pushkin", "Alexander Pushkin", "The Belkin Tales", "The Shot", "The Blizzard", "The Stationmaster", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "public domain", "English audiobook"],
    "hashtags": "#Pushkin #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "The Publisher and the Shot", "from_part": "I", "to_part": "II", "thumb_art": "11_cherries_duel",
         "blurb": "A neighbour's letter introduces the late Ivan Belkin; then an officer recalls Silvio, the man who never used his shot.",
         "title_ru": "Издатель и Выстрел",
         "blurb_ru": "Письмо соседа знакомит с покойным Иваном Белкиным; затем офицер вспоминает Сильвио, не истратившего свой выстрел."},
        {"title": "The Blizzard and the Undertaker", "from_part": "III", "to_part": "IV", "thumb_art": "21_lost_in_the_field",
         "blurb": "A runaway wedding goes wrong in the snow, and a Moscow undertaker is visited by his own customers.",
         "title_ru": "Метель и Гробовщик",
         "blurb_ru": "Тайное венчание идёт не так в метели, а московского гробовщика навещают его собственные заказчики."},
        {"title": "The Stationmaster", "from_part": "V", "to_part": "V", "thumb_art": "39_prodigal_son_pictures",
         "blurb": "A poor post-station keeper loses his beloved daughter to a passing hussar and goes to Petersburg to bring her back.",
         "title_ru": "Станционный смотритель",
         "blurb_ru": "Бедный станционный смотритель теряет любимую дочь, увезённую проезжим гусаром, и едет в Петербург, чтобы вернуть её."},
        {"title": "The Young Lady Turned Peasant", "from_part": "VI", "to_part": "VI", "thumb_art": "54_grove_meeting",
         "blurb": "Two feuding neighbours, two children who must never meet, and a landowner's daughter who plays a peasant girl.",
         "title_ru": "Барышня-крестьянка",
         "blurb_ru": "Два враждующих соседа, двое детей, которые не должны встретиться, и барышня, играющая крестьянку."}],
    "ru": {
        "title": "Повести покойного Ивана Петровича Белкина",
        "author": "Александр Пушкин",
        "names": dict(zip(K, RU)),
        "note": "Пять повестей 1830 года, изданных в 1831-м. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Болдинской осенью 1830 года Пушкин собрал пять повестей и подписал их именем выдуманного скромного помещика, покойного Ивана Петровича Белкина. Дуэлянт, не стреляющий в свой черёд; девушка, обвенчанная в метель с чужим; гробовщик, зовущий мертвецов на новоселье; бедный смотритель, потерявший дочь из-за проезжего гусара; барышня, нарядившаяся крестьянкой, чтобы встретиться с соседским сыном. Лёгкий, совершенный и человечный цикл, с которого началась русская проза.",
        "thumb_sub": "ПЯТЬ ПОВЕСТЕЙ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Пушкин #аудиокнига #русскаяклассика #Белкин #общественноедостояние",
        "tags": ["Пушкин", "Александр Пушкин", "Повести Белкина", "Выстрел", "Метель", "Станционный смотритель", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(NAMES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")

#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py); alt texts, camera focus points and fx from the painters' META (make_art.py)."""
import json, re
from make_art import NAMES, META

K = ["I", "II", "III", "IV", "V"]
EN = ["Bela", "Maxim Maximych", "Taman", "Princess Mary", "The Fatalist"]
RU = ["Бэла", "Максим Максимыч", "Тамань", "Княжна Мери", "Фаталист"]
T = json.load(open("translation_en.json", encoding="utf-8"))
scenes = json.load(open("scenes.json"))
rows = json.load(open("A_Hero_of_Our_Time_voice_script.json"))
byid = {r["id"]: r for r in rows}
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    after = sum(1 for t in T[part][:max(1, p - 1)] if not t.startswith("§ "))      # the PDF counts only the paragraphs that are not headings
    return {"part": part, "after": max(1, after), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "b01_koishaur_valley_dusk", "II": "mm01_vladikavkaz_inn_window", "III": "t02_taman_arrival_night", "IV": "pm01_pechorin_window_morning", "V": "fa01_stanitsa_card_table"}
FIGS = [fig("b06_hut_conversation_ossetians", "Tea in the hut", "Чай в сакле"), fig("b10_aul_arrival", "Arrival at the aul", "В ауле"),
        fig("b14_kazbich_tells_of_horse", "Kazbich and his horse", "Казбич и его конь"), fig("b18_azamat_baited", "Azamat is tempted", "Искушение Азамата"),
        fig("b21_maxim_visits_pechorin", "Maxim Maximych at Pechorin’s bedside", "Максим Максимыч у постели Печорина"), fig("b27_hut_the_prince_killed", "The old prince’s hut", "Сакля старого князя"),
        fig("b31_descent_gud_gora", "The descent from Gud-Gora", "Спуск с Гуд-горы"), fig("b36_bela_dancing_memory", "Bela dances", "Бэла танцует"),
        fig("b43_pechorin_confession", "Pechorin’s confession", "Исповедь Печорина"), fig("b49_bela_second_day_night", "The sickroom", "У постели Бэлы"),
        fig("mm07_gate_meeting", "At the gate", "У ворот"),
        fig("t05_taman_shore_storm_night", "The shore of Taman at night", "Берег Тамани ночью"), fig("t09_taman_girl_on_the_roof", "The girl on the roof", "Девушка на крыше"),
        fig("t14_taman_smugglers_on_shore", "Smugglers on the shore", "Контрабандисты на берегу"),
        fig("pm03_grushnitsky_at_spring", "Grushnitsky at the spring", "Грушницкий у колодца"), fig("pm06_the_dropped_glass", "The dropped glass", "Упавший стакан"),
        fig("pm09_werner_tells_the_gossip", "Werner’s gossip", "Рассказ Вернера"), fig("pm13_advice_and_the_silver_ring", "The silver ring", "Серебряное кольцо"),
        fig("pm16_gallop_on_the_steppe", "A gallop on the steppe", "Скачка по степи"), fig("pm20_waltz_and_the_drunken_gentleman", "The ball", "Бал"),
        fig("pm23_evening_at_the_ligovskoys", "Evening at the Ligovskoys’", "Вечер у Лиговских"), fig("pm28_the_chasm_walk", "The Chasm", "Провал"),
        fig("pm33_mazurka_and_supper_after_ball", "After the ball", "После бала"), fig("pm37_kislovodsk_narzan_valley", "Kislovodsk", "Кисловодск"),
        fig("pm44_mary_at_the_well_rejected", "Mary at the well", "Мери у колодца"), fig("pm49_marys_lit_window_from_the_balcony", "Mary’s lighted window", "Освещённое окно Мери"),
        fig("pm56_night_before_the_duel_reflections", "The night before", "Ночь перед дуэлью"), fig("pm59_morning_ride_into_the_gorge", "Morning ride into the gorge", "Утром в ущелье"),
        fig("pm64_the_ledge_before_the_shots", "The ledge", "Площадка над пропастью"), fig("pm69_veras_letter_continued", "Vera’s letter", "Письмо Веры"),
        fig("pm73_princess_ligovskaya_proposes", "Princess Ligovskaya", "Княгиня Лиговская"),
        fig("fa05_ace_of_hearts_falls", "The card", "Карта"), fig("fa09_village_crowd_before_hut", "The crowd before the hut", "Толпа у избы")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

# glossary: chosen from the translators' notes (glossary_raw.json), in the order of the book
raw = {}
for a, b in json.load(open("glossary_raw.json", encoding="utf-8")):
    raw.setdefault(a.lower(), (a, b))
WANT = ["Line", "Tiflis", "post-horses", "chinar", "duhan", "saklya", "aul", "burka", "beshmet", "cherkeska, beshmet", "kunak", "dzhigit", "abrek", "yaman", "gurda", "kalym", "bouza", "peri",
        "Karagyoz", "Cross Mountain", "Kabarda", "Circassian", "Ossetian", "Chechen", "Tatar", "giaour", "Yermolov", "Stavropol", "okazia", "Vladikavkaz", "Kazbek", "samovar", "Kakhetian",
        "staff-captain", "ensign", "cadet", "verst", "sazhen", "rouble", "kopeck", "ducat", "Taman", "Gelendzhik", "Black Sea Cossacks", "undine", "Mignon", "stanitsa", "esaul", "chikhir", "faro",
        "Elizabeth Spring", "Aeolian Harp", "the Chasm", "Kislovodsk", "Narzan", "Essentuki", "numbered button, numbered cap", "lorgnette", "aide-de-camp", "dragoon", "second", "mazurka", "quadrille",
        "Assembly of Nobility", "souls", "archaluk", "balka", "Nogai arba", "fievre lente", "gris de perles", "couleur puce", "Mon Dieu, un Circassien!", "C'est impayable", "Finita la comedia", "Tasso"]
GLOSS = []
for w in WANT:
    if w.lower() in raw:
        GLOSS.append(list(raw[w.lower()]))
    else:
        print("no gloss for", w)

SRC_EN = ("Russian text from lib.ru (the edition of 1969 in four volumes, as also on az.lib.ru and ru.wikisource.org), compared word for word with those two copies; four scanning slips and one stray quotation mark "
          "were put right, the editors’ notes and translations of foreign words were left out, and dialogue dashes and quotation marks are given in their usual form. The Foreword is the author’s preface "
          "to the second edition (1841). The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст по lib.ru (издание 1969 года; тот же текст на az.lib.ru и в русской Викитеке), сверенный слово в слово с этими двумя копиями; исправлены четыре описки сканирования и один лишний знак кавычки, "
          "примечания составителей и переводы иностранных слов опущены, тире и кавычки диалогов приведены к обычному виду. Предисловие — предисловие автора ко второму изданию (1841). "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

EPS = [
    ("Bela, Part One: The Wedding and the Horse", "Бэла, часть первая: свадьба и конь", "b14_kazbich_tells_of_horse", {"from_part": "I", "to_part": "I", "to_paragraph": 186},
     "On the road through the Koishaur valley the young narrator meets Staff-Captain Maxim Maximych, who tells him of Pechorin, of a wedding in a mountain village and of the finest horse in Kabarda.",
     "На дороге через Койшаурскую долину молодой рассказчик встречает штабс-капитана Максима Максимыча, и тот рассказывает ему о Печорине, о свадьбе в горном ауле и о лучшем коне Кабарды.",
     [["I", 1, "Foreword"], ["I", 6, "The Koishaur valley"], ["I", 58, "The fortress"], ["I", 65, "The wedding at the aul"], ["I", 79, "Kazbich and his horse"], ["I", 134, "Pechorin’s bargain"]],
     [["I", 1, "Предисловие"], ["I", 6, "Койшаурская долина"], ["I", 58, "Крепость"], ["I", 65, "Свадьба в ауле"], ["I", 79, "Казбич и его конь"], ["I", 134, "Уговор Печорина"]]),
    ("Bela, Part Two: Over the Cross Mountain", "Бэла, часть вторая: через Крестовую гору", "b34_blizzard_to_kobi", {"from_part": "I", "from_paragraph": 187, "to_part": "I"},
     "Snow on the Gud-Gora pass, and the rest of the captain’s story: Bela in the fortress, Pechorin’s restlessness, Kazbich’s revenge and the end of the tale.",
     "Метель на Гуд-горе, а в рассказе штабс-капитана о Бэле — крепость, скука Печорина, месть Казбича и конец повести.",
     [["I", 187, "Gud-Gora"], ["I", 195, "The blizzard"], ["I", 209, "Bela in the fortress"], ["I", 244, "Pechorin’s confession"], ["I", 254, "The chase"], ["I", 273, "After the death"]],
     [["I", 187, "Гуд-гора"], ["I", 195, "Метель"], ["I", 209, "Бэла в крепости"], ["I", 244, "Исповедь Печорина"], ["I", 254, "Погоня"], ["I", 273, "После"]]),
    ("Maxim Maximych and Taman", "Максим Максимыч и Тамань", "t14_taman_smugglers_on_shore", {"from_part": "II", "to_part": "III"},
     "At Vladikavkaz the old captain waits for the man he has loved, and the narrator reads the first pages of Pechorin’s journal: a night in the worst little town of all the seaports, and a girl who is not what she seems.",
     "Во Владикавказе старый штабс-капитан ждёт друга, а рассказчик читает первые страницы журнала Печорина: ночь в самом скверном городишке и девушка, которая совсем не то, чем кажется.",
     [["II", 1, "Vladikavkaz"], ["II", 42, "The meeting at the gate"], ["II", 68, "The papers"], ["III", 1, "Pechorin’s Journal: Preface"], ["III", 9, "Taman: the hut"], ["III", 40, "The girl"], ["III", 48, "The night boat"]],
     [["II", 1, "Владикавказ"], ["II", 42, "Встреча у ворот"], ["II", 68, "Бумаги"], ["III", 1, "Журнал Печорина: предисловие"], ["III", 9, "Тамань: хата"], ["III", 40, "Девушка"], ["III", 48, "Ночная лодка"]]),
    ("Princess Mary, Part One: The Waters", "Княжна Мери, часть первая: воды", "pm05_dramatic_pose_at_the_well", {"from_part": "IV", "to_part": "IV", "to_paragraph": 183},
     "May at Pyatigorsk: the company of the waters, the cadet Grushnitsky in his soldier’s greatcoat, Doctor Werner, and the young Princess Mary at the spring. Pechorin begins his game.",
     "Май в Пятигорске: водяное общество, юнкер Грушницкий в солдатской шинели, доктор Вернер и юная княжна Мери у колодца. Печорин начинает свою игру.",
     [["IV", 1, "May 11th: Pyatigorsk"], ["IV", 22, "The well"], ["IV", 45, "Werner"], ["IV", 99, "May 16th"], ["IV", 124, "The grotto"], ["IV", 148, "The ride"], ["IV", 161, "Night on the boulevard"]],
     [["IV", 1, "11 мая: Пятигорск"], ["IV", 22, "У колодца"], ["IV", 45, "Вернер"], ["IV", 99, "16 мая"], ["IV", 124, "Грот"], ["IV", 148, "Прогулка"], ["IV", 161, "Ночь на бульваре"]]),
    ("Princess Mary, Part Two: The Ball", "Княжна Мери, часть вторая: бал", "pm20_waltz_and_the_drunken_gentleman", {"from_part": "IV", "from_paragraph": 184, "to_part": "IV", "to_paragraph": 423},
     "The ball at the Assembly, the mazurka, the evenings at the Ligovskoys’, the Chasm and the long supper after the second ball; Vera leaves, and the game with Mary goes on.",
     "Бал в Собрании, мазурка, вечера у Лиговских, Провал и ужин после второго бала; Вера уезжает, а игра с Мери продолжается.",
     [["IV", 184, "May 21st: the ball"], ["IV", 211, "The mazurka"], ["IV", 250, "The Ligovskoys"], ["IV", 302, "The Chasm"], ["IV", 342, "June 5th: the second ball"], ["IV", 393, "Vera’s carriage"]],
     [["IV", 184, "21 мая: бал"], ["IV", 211, "Мазурка"], ["IV", 250, "У Лиговских"], ["IV", 302, "Провал"], ["IV", 342, "5 июня: второй бал"], ["IV", 393, "Карета Веры"]]),
    ("Princess Mary, Part Three: Kislovodsk", "Княжна Мери, часть третья: Кисловодск", "pm39_ring_rock_and_the_ford", {"from_part": "IV", "from_paragraph": 424, "to_part": "IV", "to_paragraph": 604},
     "At Kislovodsk Vera returns, the ride to the Ring Rock ends in a confession, and the cadet’s friends prepare a plot. The night before the duel and the morning ride into the gorge.",
     "В Кисловодске возвращается Вера, прогулка к Кольцу-горе кончается признанием, а друзья юнкера готовят заговор. Ночь перед дуэлью и утренний путь в ущелье.",
     [["IV", 424, "June 10th: Kislovodsk"], ["IV", 443, "The ford"], ["IV", 457, "The plot"], ["IV", 484, "June 14th–15th"], ["IV", 511, "June 16th"], ["IV", 547, "The night before"], ["IV", 561, "Into the gorge"]],
     [["IV", 424, "10 июня: Кисловодск"], ["IV", 443, "Брод"], ["IV", 457, "Заговор"], ["IV", 484, "14–15 июня"], ["IV", 511, "16 июня"], ["IV", 547, "Ночь перед дуэлью"], ["IV", 561, "В ущелье"]]),
    ("The Duel and The Fatalist", "Дуэль и Фаталист", "pm59_morning_ride_into_the_gorge", {"from_part": "IV", "from_paragraph": 605, "to_part": "V"},
     "The ledge above the gorge, the conditions of the duel and its aftermath; Vera’s letter, a last talk with Princess Mary, and then ‘The Fatalist’: a bet over a card table, a pistol, and a night in a Cossack village.",
     "Площадка над пропастью, условия дуэли и её последствия; письмо Веры, последний разговор с княжной Мери, а затем «Фаталист»: пари за карточным столом, пистолет и ночь в казачьей станице.",
     [["IV", 605, "The ledge"], ["IV", 656, "The two notes"], ["IV", 663, "Vera’s letter"], ["IV", 680, "Princess Ligovskaya"], ["IV", 693, "The last talk with Mary"], ["V", 1, "The Fatalist"], ["V", 64, "The village crowd"], ["V", 82, "The fortress"]],
     [["IV", 605, "Площадка"], ["IV", 656, "Две записки"], ["IV", 663, "Письмо Веры"], ["IV", 680, "Княгиня Лиговская"], ["IV", 693, "Последний разговор с Мери"], ["V", 1, "Фаталист"], ["V", 64, "Толпа у избы"], ["V", 82, "Крепость"]]),
]
EPISODES = []
for t, tr, art, span, bl, blr, ch, chr_ in EPS:
    EPISODES.append({"title": t, **span, "thumb_art": art, "blurb": bl, "title_ru": tr, "blurb_ru": blr, "chapters": ch, "chapters_ru": chr_})

B = {
    "slug": "a-hero-of-our-time",
    "prefix": "A_Hero_of_Our_Time",
    "lang": "en",
    "title": "A Hero of Our Time",
    "author": "Mikhail Lermontov",
    "author_ru": "Михаил Лермонтов",
    "year": 1840,
    "title_original": "Герой нашего времени",
    "publication_note": "first published in 1840, with the author’s foreword added to the second edition of 1841; five tales of the Caucasus about the officer Pechorin, told by a travelling narrator, by an old staff-captain and by Pechorin himself in his journal",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": ART,
    "figures": FIGS,
    "scenes": scenes,
    "art_alt": {n: META[n]["alt"] for n in NAMES},
    "focus": {n: META[n]["focus"] for n in NAMES},
    "fx": {n: META[n]["fx"] for n in NAMES if META[n].get("fx")},
    "glossary": GLOSS,
    "thumb_art": "b34_blizzard_to_kobi",
    "thumb_position": "50% 60%",
    "thumb_sub": "A NOVEL<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#12163a", "#1a1220"],
    "summary": "A young officer on the Caucasian line, a cold-hearted, brilliant man bored with everything: five tales of Pechorin, told by a travelling writer, by a plain old captain and by Pechorin himself in his journal. The first great Russian novel of the superfluous man.",
    "site_description": "On a mountain road in the Caucasus a young officer-writer falls in with an old staff-captain, Maxim Maximych, who tells him about a man he served with: Grigory Alexandrovich Pechorin, brave, clever, bored and cruel without meaning to be. We hear of Bela, the Circassian princess he won and lost; of a night among smugglers at Taman; and then, in Pechorin’s own journal, of the summer at the spa of Pyatigorsk and Kislovodsk, of the cadet Grushnitsky, the cold Doctor Werner, Princess Mary and a woman he once loved, and of a duel on a ledge above a gorge. The book ends with a wager on fate, ‘The Fatalist’. Lermontov wrote the novel in his twenties and was killed in a duel at twenty-six. This audiobook gives the whole text, including the author’s foreword, in a new English translation, in a full cast.",
    "tags": ["Lermontov", "Mikhail Lermontov", "A Hero of Our Time", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "Pechorin", "Caucasus", "public domain", "English audiobook"],
    "hashtags": "#Lermontov #audiobook #classicliterature #russianliterature #AHeroOfOurTime #publicdomain",
    "episodes": EPISODES,
    "ru": {
        "title": "Герой нашего времени",
        "author": "Михаил Лермонтов",
        "names": dict(zip(K, RU)),
        "note": "Роман 1840 года; издание для чтения с предисловием автора ко второму изданию и оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "На горной дороге на Кавказе молодой офицер-путешественник встречает старого штабс-капитана Максима Максимыча, и тот рассказывает ему о человеке, с которым вместе служил: Григории Александровиче Печорине, храбром, умном, скучающем и жестоком, сам того не желая. Мы услышим о Бэле, черкесской княжне, которую он получил и потерял; о ночи у контрабандистов в Тамани; а затем, в собственном журнале Печорина, о лете на водах в Пятигорске и Кисловодске, о юнкере Грушницком, холодном докторе Вернере, княжне Мери и женщине, которую он когда-то любил, и о дуэли на площадке над пропастью. Книга кончается пари о судьбе — «Фаталистом». Лермонтов написал роман двадцати с небольшим лет и был убит на дуэли в двадцать шесть. Это полный текст, с предисловием автора, в исполнении артистов по ролям.",
        "thumb_sub": "РОМАН<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Лермонтов #аудиокнига #русскаяклассика #ГеройНашегоВремени #общественноедостояние",
        "tags": ["Лермонтов", "Михаил Лермонтов", "Герой нашего времени", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "роман", "Печорин", "Кавказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used <= set(NAMES), used - set(NAMES)
assert set(B["art"].values()) <= set(NAMES) and {f["art"] for f in B["figures"]} <= set(NAMES) and {e["thumb_art"] for e in EPISODES} <= set(NAMES)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "scene pictures,", len(NAMES), "pictures drawn,", len(FIGS), "figures,", len(GLOSS), "glossary entries")
unused = sorted(set(NAMES) - used)
print("drawn but not used as a scene start (merged):", len(unused))

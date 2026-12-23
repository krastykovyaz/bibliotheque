#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV"]
EN = ["Act One · The Play by the Lake", "Act Two · The Croquet Lawn", "Act Three · The Dining-Room", "Act Four · Two Years Later"]
RU = ["Действие первое · Спектакль у озера", "Действие второе · Площадка для крокета", "Действие третье · Столовая", "Действие четвёртое · Два года спустя"]

ALT = {
    "01_stage_dusk": "At dusk in the park a home-made stage with a closed red curtain stands across the avenue; Masha in black and Medvedenko come walking back from the lake",
    "02_masha_medvedenko": "Masha in black and the thin schoolteacher Medvedenko sit on a bench before the closed stage curtain, talking",
    "03_sorin_treplev": "Old Sorin sits on a chair leaning on his stick while his nephew Treplev, standing, straightens his tie before the stage",
    "04_petals": "Treplev and his uncle Sorin sit side by side on chairs; Treplev plucks the petals of a daisy and they fall",
    "05_nina_arrives": "Treplev runs with outstretched hands towards Nina in her white dress as the moon rises; Sorin chuckles on his chair",
    "06_by_the_elm": "Under a dark elm in the moonlight Treplev and Nina stand close together, holding hands",
    "07_polina_dorn": "Polina Andreyevna holds out a pair of galoshes and scolds Dr Dorn, who hums and turns away, in the dusk by a lamp-post",
    "08_audience": "The household gathers before the stage: Arkadina on Sorin’s arm, Trigorin, Shamrayev, Medvedenko and Masha, while Treplev waits by the curtain",
    "09_nina_on_rock": "The curtain is open on the moonlit lake: Nina, all in white, sits on a great rock above the water, pale marsh lights floating near her",
    "10_curtain_falls": "Treplev furious, fist raised, stands before the falling curtain; Arkadina and Sorin watch in surprise",
    "11_evening_group": "Arkadina lights a cigarette beside Sorin, Trigorin and Dr Dorn in the moonlight before the stage",
    "12_nina_meets": "Nina comes out from behind the stage; Arkadina kisses her and presents the writer Trigorin, hat in hand, who stands a little apart",
    "13_nina_leaves": "Sorin begs Nina to stay one hour more while she turns to hurry away; Arkadina looks on",
    "14_dorn_treplev": "Dr Dorn embraces the trembling Treplev beside the dark stage and a lamp-post",
    "15_masha_dorn": "Masha leans her head on Dr Dorn’s chest; the snuffbox he threw lies in the grass",
    "16_croquet_lawn": "On a sunny croquet lawn by the lake Arkadina and Masha stand side by side to compare their ages while Dr Dorn reads on a bench in the shade of a lime tree",
    "17_sorin_chair": "Medvedenko wheels old Sorin in his chair along the lawn; Arkadina and Nina sit embracing on a bench",
    "18_horses_quarrel": "The steward Shamrayev, arms flung out, refuses Arkadina the horses while Sorin looks on; a hay cart stands in the field behind",
    "19_polina_plea": "Polina Andreyevna clasps Dr Dorn’s arm and pleads with him; Nina picks flowers in the distance",
    "20_seagull_feet": "Treplev, a gun on his shoulder, has laid a white seagull on the grass at Nina’s feet; she steps back",
    "21_trigorin_notebook": "By the lake Trigorin, fishing rods at his side, writes in his notebook; Nina comes up to him",
    "22_trigorin_confession": "Trigorin sits on a bench by the lake, speaking with one hand raised, and Nina listens; in the sky floats a cloud like a grand piano",
    "23_far_shore": "Nina points across the lake to her mother’s house on the far shore; Trigorin stands beside her and the seagull lies on the bench",
    "24_arkadina_window": "Arkadina leans from the window of the house and calls to Trigorin, while Nina stands in the foreground",
    "25_dining_masha_trigorin": "In the dining-room hung with trunks and hat-boxes, Trigorin breakfasts at the table and Masha stands by it pouring vodka",
    "26_medallion": "Nina holds out a small gold medallion to Trigorin in the dining-room",
    "27_money": "Arkadina refuses her brother Sorin, in tail-coat and star, any money; trunks stand packed around them",
    "28_sorin_faint": "Sorin sways, faint, in Arkadina’s arms; Treplev with a bandaged head and Medvedenko come in",
    "29_bandage": "Arkadina bandages the head of Treplev, who sits on a chair, beside the medicine cupboard",
    "30_mother_son_quarrel": "Treplev, his bandage torn off, and Arkadina face each other in a bitter quarrel",
    "31_trigorin_arkadina": "Trigorin presses his hand to his forehead as Arkadina trembles before him in the dining-room",
    "32_arkadina_kneels": "Arkadina kneels and clasps Trigorin’s knees while he tries to raise her",
    "33_departure": "In the hall, among trunks, Arkadina is helped into her hat and cloak; Shamrayev, Polina Andreyevna with a basket of plums, the maid, Yakov, the cook and Sorin crowd round to see her off",
    "34_nina_kiss": "Nina leans her head on Trigorin’s breast in the hall by the window",
    "35_study_night": "On a stormy evening in the lamplit study Masha and Medvedenko stand near the writing-table and the divan",
    "36_bed": "Polina Andreyevna and Masha make up a bed on the divan; Treplev sits silent at his desk and Medvedenko turns to go",
    "37_sorin_wheeled": "Sorin sits in his wheeled chair in the study, with Dr Dorn standing near, Polina Andreyevna and Masha seated, Medvedenko aside",
    "38_footstool": "Treplev sits on a footstool at Sorin’s feet while Dr Dorn stands thinking and Masha watches Treplev",
    "39_arrival": "Arkadina, Trigorin and Shamrayev come into the study from the rain; Masha, Treplev and Dr Dorn greet them",
    "40_lotto": "Around a card table lit by candles Arkadina, Trigorin, Masha, Dr Dorn and Shamrayev play lotto; Sorin sleeps in his chair and Treplev stands apart",
    "41_treplev_writing": "Alone at his desk in the lamplight Treplev reads over his manuscript with the storm at the window",
    "42_nina_enters": "Nina, in a dark cape, steps in from the stormy terrace through the glass door; Treplev stands before her",
    "43_nina_talk": "Nina and Treplev sit near the lamp, holding each other’s hands, with an armchair set against the door",
    "44_nina_faith": "Nina stands, hands lifted, speaking of faith and endurance while Treplev sits listening",
    "45_seagull_cupboard": "Shamrayev takes a stuffed seagull from the cupboard to show Trigorin; Arkadina, Polina Andreyevna and Masha sit at the card table",
    "46_last_scene": "Arkadina starts at the card table, a hand to her face; Dr Dorn walks calmly to the right-hand door as Trigorin and Masha look round",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({"09_nina_on_rock": [[0.5, 0.55], [0.5, 0.8], [0.72, 0.3]], "20_seagull_feet": [[0.5, 0.6], [0.62, 0.9], [0.35, 0.6]], "46_last_scene": [[0.5, 0.55], [0.25, 0.65], [0.7, 0.55]],
              "01_stage_dusk": [[0.5, 0.45], [0.2, 0.8], [0.78, 0.6]], "24_arkadina_window": [[0.5, 0.45], [0.25, 0.7], [0.75, 0.7]]})
CANDLE = ["35_study_night", "36_bed", "37_sorin_wheeled", "38_footstool", "39_arrival", "40_lotto", "41_treplev_writing", "42_nina_enters", "43_nina_talk", "44_nina_faith",
          "45_seagull_cupboard", "46_last_scene", "07_polina_dorn", "14_dorn_treplev"]
FX = {n: "flicker" for n in CANDLE}
FX.update({"42_nina_enters": "rain"})

# the act pictures of the PDF, and the framed pictures inside the acts: (act, paragraph the picture follows, picture, caption, caption_ru)
ART = {"I": "01_stage_dusk", "II": "16_croquet_lawn", "III": "25_dining_masha_trigorin", "IV": "35_study_night"}
HEAD_AT = {"I": 18, "II": 1, "III": 1, "IV": 1}        # the paragraph of the act heading: the text of the act starts after it


TR = json.load(open("translation_en.json", encoding="utf-8"))


def fig(part, par, art, cap, cap_ru):
    """"after" counts the paragraphs that are not '§ ' headings, up to and including paragraph `par` of the act"""
    return {"part": part, "after": sum(1 for t in TR[part][:par] if not t.startswith("§ ")), "art": art, "caption": cap, "caption_ru": cap_ru}


FIGS = [
    fig("I", 72, "06_by_the_elm", "“Why is it so dark?”", "«Отчего оно такое темное?»"),
    fig("I", 124, "09_nina_on_rock", "“All lives, all lives, all lives...”", "«Все жизни, все жизни, все жизни...»"),
    fig("I", 174, "12_nina_meets", "“He is famous, but he has a simple soul.”", "«Он знаменитость, но у него простая душа».")
    , fig("II", 62, "18_horses_quarrel", "“Carriage horses? And where shall I get collars?”", "«Выездные? А где я возьму хомуты?»")
    , fig("II", 98, "20_seagull_feet", "“I lay it at your feet.”", "«Кладу у ваших ног».")
    , fig("II", 119, "22_trigorin_confession", "“I feel that I am devouring my own life.”", "«Я чувствую, что съедаю собственную жизнь».")
    , fig("III", 25, "26_medallion", "“I beg you to accept from me, as a keepsake, this little medallion.”", "«Я прошу вас принять от меня на память вот этот маленький медальон».")
    , fig("III", 128, "32_arkadina_kneels", "“You, the last page of my life!”", "«Ты, последняя страница моей жизни!»")
    , fig("III", 152, "33_departure", "“Do make us happy with a little letter!”", "«Письмецом бы осчастливили!»")
    , fig("IV", 36, "36_bed", "“A woman, Kostya, needs nothing, only to be looked at kindly.”", "«Женщине, Костя, ничего не нужно, только взгляни на нее ласково».")
    , fig("IV", 96, "38_footstool", "“Now she is here.”", "«Теперь она здесь».")
    , fig("IV", 138, "40_lotto", "“It’s a dull game, but if you get used to it, it’s all right.”", "«Игра скучная, но если привыкнуть к ней, то ничего».")
    , fig("IV", 211, "43_nina_talk", "“I am a seagull... No, that’s not it.”", "«Я — чайка... Нет, не то».")
    , fig("IV", 232, "44_nina_faith", "“Know how to bear your cross, and have faith.”", "«Умей нести свой крест и веруй».")
]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

gl = [
    ["verst", "a Russian measure of distance, about 1.07 kilometres (two-thirds of a mile)."],
    ["ruble, kopeck", "a ruble is a hundred kopecks; twenty-three rubles a month was a very poor salary."],
    ["pood", "a weight of about 16 kilograms (36 pounds)."],
    ["townsman (meshchanin)", "a member of the lower middle class of the towns; Treplev is ashamed of the word, and his mother throws it at him."],
    ["Actual State Councillor", "a high civil rank, addressed as “Your Excellency”: Sorin served in the judicial department."],
    ["zemstvo", "the elected district council of provincial Russia."],
    ["Duse", "Eleonora Duse (1858-1924), the great Italian actress, whom Arkadina cannot bear to hear praised."],
    ["La dame aux camélias", "Dumas the younger’s play, known to the English as “Camille”; one of Arkadina’s favourite parts."],
    ["Maupassant", "said to lunch at the foot of the Eiffel Tower because it was the one place in Paris from which he could not see it."],
    ["Poprishchin", "the clerk who goes mad in Gogol’s Diary of a Madman."],
    ["Slavyansky Bazaar", "a well-known Moscow hotel and restaurant."],
    ["Konstantin Gavrilovich, Kostya, Konstantin Gavrilych", "the full name with patronymic, the pet name, and the spoken short form the servants use."],
    ["lotto", "a numbers game played at home in the evening: a caller draws numbers and players cover them on their cards."],
]

# acts run together into episodes of 40-60 minutes; the minutes are those printed by build_inputs.py (150 words a minute)
EP = [("I", "II", "09_nina_on_rock", "The Play by the Lake and the Seagull", "Спектакль у озера и чайка",
       "A summer evening on Sorin’s estate: a play on a home-made stage, a quarrel between a famous actress and her son, a young girl who dreams of the stage and a famous writer. A few days later, on the croquet lawn, a seagull is laid at a girl’s feet.",
       "Летний вечер в усадьбе Сорина: пьеса на наскоро сколоченной эстраде, ссора знаменитой актрисы с сыном, девушка, мечтающая о сцене, и знаменитый писатель. Через несколько дней на площадке для крокета к ногам девушки кладут чайку."),
      ("III", "IV", "46_last_scene", "The Departure and Two Years Later", "Отъезд и два года спустя",
       "A day of leave-takings in the dining-room: a bandage, a quarrel, a plea on the knees and a farewell. Then, two years later, on a stormy night the same people gather in the same house to play lotto, and someone comes in from the garden.",
       "День отъезда в столовой: повязка, ссора, мольба на коленях и прощание. Потом, два года спустя, в бурную ночь те же люди собираются в том же доме играть в лото, и кто-то входит из сада.")]

scenes = json.load(open("scenes.json", encoding="utf-8"))
SRC_EN = ("Russian text from ru.wikisource.org (the text of the Complete Works of A. P. Chekhov, vol. 13, Moscow, 1978, via feb-web.ru), compared word for word with az.lib.ru; "
          "only a few plain scanning errors are corrected (stress marks, two Latin letters, three HTML entities), every correction restores a word or a mark and nothing is cut. "
          "The English translation was made for this edition, speech for speech and direction for direction.")
SRC_RU = ("Текст из русской Викитеки (по Полному собранию сочинений А. П. Чехова, т. 13, М., 1978, через feb-web.ru), сверенный слово в слово с az.lib.ru; исправлены лишь "
          "несколько явных ошибок распознавания (знаки ударения, две латинские буквы, три html-сущности), каждая правка восстанавливает знак или слово, ничего не сокращено. "
          "Английский перевод сделан для этого издания, реплика за репликой и ремарка за ремаркой.")

B = {
    "slug": "the-seagull", "prefix": "The_Seagull", "lang": "en", "title": "The Seagull", "author": "Anton Chekhov", "author_ru": "Антон Чехов", "year": 1896, "title_original": "Чайка",
    "publication_note": "written in 1895 and first published in 1896 in the magazine «Русская мысль»; first staged at the Alexandrinsky Theatre in St Petersburg on 17 October 1896",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "text_note": "A play: the names before the speeches are the speakers, the stage directions are set in italics and read by the narrator in the audiobook.",
    "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": FIGS, "scenes": scenes, "art_alt": ALT, "focus": FOCUS, "fx": FX,
    "glossary": gl, "thumb_art": "09_nina_on_rock", "thumb_position": "50% 50%", "thumb_sub": "A PLAY IN FOUR ACTS<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#0a1030", "#14204a"],
    "summary": "A famous actress, her young playwright son, a celebrated writer and a girl who dreams of the stage meet at a lake in the country. Chekhov’s play of 1896, complete, every character in a voice of his own.",
    "site_description": "One summer evening on the estate of the ailing Pyotr Sorin a household gathers to watch a play. Konstantin Treplev has written it for the girl he loves, Nina Zarechnaya, and he wants his mother, the famous actress Irina Arkadina, and her lover, the fashionable writer Boris Trigorin, to see something new. The play is stopped, the quarrel that follows sets everything moving: Nina is drawn to Trigorin and to the stage; Masha loves Treplev and will marry a schoolteacher she does not love; Arkadina holds Trigorin with all her charm; and over all of them lie a lake, a dead seagull and a long wait. Two years later the same people meet in the same house on a stormy night. The Seagull (1896) failed at its premiere at the Alexandrinsky Theatre in St Petersburg, and it was the Moscow Art Theatre’s staging of 1898 that made the play famous. This full-cast audiobook gives every character a voice of his own and the stage directions to a narrator, in a new English translation made for this edition.",
    "tags": ["Chekhov", "Anton Chekhov", "The Seagull", "Chayka", "play", "drama", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "theatre", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #TheSeagull #audiobook #classicliterature #russianliterature #play #publicdomain",
    "episodes": [{"title": t, "from_part": a, "to_part": b, "thumb_art": art, "blurb": bl, "title_ru": tr, "blurb_ru": blr} for a, b, art, t, tr, bl, blr in EP],
    "ru": {
        "title": "Чайка", "author": "Антон Чехов", "names": dict(zip(K, RU)),
        "note": "Комедия в четырёх действиях, 1896. Издание для чтения с оригинальными иллюстрациями; имена перед репликами — говорящие, ремарки набраны курсивом.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия действий (после слов «Действие первое» и т. д.) и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Летним вечером в усадьбе больного Петра Сорина собираются смотреть спектакль. Константин Треплев написал пьесу для любимой девушки, Нины Заречной, и хочет показать что-то новое матери, знаменитой актрисе Ирине Аркадиной, и её возлюбленному, модному писателю Борису Тригорину. Спектакль прерван, а ссора, которая следует за ним, приводит в движение всё: Нину тянет к Тригорину и к сцене; Маша любит Треплева и выйдет замуж за нелюбимого учителя; Аркадина всем своим обаянием удерживает Тригорина; а над всеми лежит озеро, убитая чайка и долгое ожидание. Два года спустя те же люди встречаются в том же доме в бурную ночь. «Чайка» (1896) провалилась на премьере в Александринском театре, а славу пьесе принесла постановка Московского Художественного театра в 1898 году. В этой аудиокниге по ролям у каждого героя свой голос, а ремарки читает рассказчик.",
        "thumb_sub": "ПЬЕСА В ЧЕТЫРЁХ ДЕЙСТВИЯХ<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Чехов #Чайка #аудиокнига #русскаяклассика #пьеса #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Чайка", "пьеса", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "школьная программа", "слушать пьесу"]},
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures,", len(gl), "glossary entries")

#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII"]
EN = ["A Summer Morning", "The House of Lasunskaya", "Rudin Arrives", "Morning in the Study", "Natalya Alexeyevna", "Lezhnev on Rudin", "The Garden and the Arbour", "The Visit",
      "Avdyukhin’s Pond", "A Letter from Rudin", "The Departure", "Two Years Later", "Epilogue"]
RU = ["Летнее утро", "Дом Ласунской", "Появление Рудина", "Утро в кабинете", "Наталья Алексеевна", "Лежнев о Рудине", "Сад и беседка", "Визит",
      "Авдюхин пруд", "Письмо Рудина", "Отъезд", "Два года спустя", "Эпилог"]

ALT = {
    "01_field_walk": "Alexandra Pavlovna in a white dress and straw hat walks along a track through rippling rye, a little Cossack page behind her",
    "03_hut_inside": "In a smoky peasant hut Alexandra Pavlovna stands before the sick woman’s bench, an old peasant beside her",
    "04_lezhnev_droshky": "Lezhnev in a nankeen coat on a low racing droshky halts beside Alexandra Pavlovna on a country road",
    "05_road_home": "Alexandra Pavlovna walks home alone along the track through the rye with downcast eyes",
    "06_pandalevsky_road": "Pandalevsky, small and glossy, leads Alexandra Pavlovna by the arm along the road through the fields",
    "06b_pandalevsky_flower": "Pandalevsky offers Alexandra Pavlovna a blue cornflower on the road",
    "07_basistov_children": "The young tutor Basistov walks along the road with two small boys and an armful of books",
    "08_lasunskaya_house": "The country house of Darya Mikhailovna Lasunskaya, with its white columns, a footman and the lady herself on the lawn",
    "09_darya_study": "In her study Darya Mikhailovna sits at ease while Pandalevsky stands bowing before her",
    "10_pigasov_portrait": "In the drawing-room the thin, grey, sour Pigasov holds forth, Darya Mikhailovna looking on",
    "11_drawing_room_pandalevsky": "In the drawing-room Pandalevsky bows to Darya Mikhailovna on the sofa while Natalya stands near",
    "12_pigasov_hobby": "Pigasov on his hobby-horse gestures in the drawing-room; Darya Mikhailovna, Alexandra Pavlovna and Pandalevsky listen",
    "13_basistov_pigasov": "Pigasov reads a scrap of Ukrainian verse to the eager Basistov while Darya Mikhailovna looks on",
    "14_natalya_alexandra": "Natalya at her embroidery frame talks quietly with Alexandra Pavlovna in the drawing-room",
    "15_waiting_dinner": "The dinner table laid and candlelit, the company waiting for the baron who does not come",
    "16_tarantass_arrives": "At dusk a small tarantass drives up to the lit house, and Rudin steps down to the footman",
    "17_rudin_enters": "Rudin, tall and swarthy, enters the lamplit drawing-room and bows to Darya Mikhailovna",
    "18_rudin_pigasov": "Rudin and Pigasov face each other in the drawing-room; Darya Mikhailovna and Volyntsev watch",
    "19_salon_listening": "Rudin speaks with a raised hand while the whole drawing-room listens: Darya Mikhailovna, Natalya, Basistov, Volyntsev",
    "20_tocqueville": "Darya Mikhailovna holds out a French pamphlet to Rudin while Pigasov sulks in his corner",
    "21_rudin_vanity": "Rudin, one hand lifted, speaks on vanity to Natalya, Darya Mikhailovna and Volyntsev",
    "22_write_phrase": "Pigasov notes down a phrase of Rudin’s at the lamp-lit table while Darya Mikhailovna smiles",
    "23_window_night": "By the open window on a moonlit night Rudin tells of his student days in Germany, Natalya and Darya Mikhailovna listening",
    "24_pandalevsky_bedroom": "Pandalevsky in his shirt-sleeves undresses by candlelight, murmuring to himself",
    "25_rudin_study": "In Darya Mikhailovna’s study in the morning she sits while Rudin stands smoking his cigarette",
    "26_darya_rudin_talk": "Darya Mikhailovna and Rudin talk across the study, books on the table between them",
    "27_lezhnev_study": "Lezhnev, stout, in his nankeen coat, comes into the study to Darya Mikhailovna and Rudin",
    "28_lezhnev_leaves": "Lezhnev takes his leave of Darya Mikhailovna in the study after the business of the steward",
    "29_natalya_portrait": "Natalya, slim, dark, thoughtful, sits reading in her room while Mlle Boncourt watches",
    "30_terrace_walk": "On the terrace Natalya, Mlle Boncourt and Rudin set out for a walk in the garden",
    "31_garden_rudin_speaks": "In the garden alley Rudin speaks with great feeling to Natalya, Mlle Boncourt behind",
    "32_salon_evening": "An evening in the drawing-room: Darya Mikhailovna, Natalya, Rudin speaking and Volyntsev listening",
    "33_lezhnev_alexandra": "Lezhnev talks with Alexandra Pavlovna by the lamp in the evening",
    "34_lezhnev_walks": "Lezhnev paces the room while Alexandra Pavlovna sits and listens",
    "35_rudin_in_house": "Rudin at home in Darya Mikhailovna’s house, with Basistov, Pandalevsky and the lady herself",
    "36_rudin_natalya_books": "Natalya and Rudin speak together in the study among books",
    "37_natalya_embroidery": "Natalya at the window with her embroidery frame while Rudin stands over her",
    "38_love_talk": "Rudin speaks of love, Natalya listening, Mlle Boncourt shocked in the corner",
    "39_natalya_night_room": "Natalya sits on her little bed by a candle in thought",
    "41_alexandra_lezhnev_walk": "Alexandra Pavlovna and Lezhnev walk in a garden alley",
    "42_lezhnev_pacing": "Lezhnev paces before Alexandra Pavlovna, telling the story of his youth",
    "43_pokorsky_circle": "A dim Moscow student room: young men round a candle, Rudin speaking among them",
    "44_student_eloquent": "Young Rudin stands in the middle of the student room declaiming while his friends listen",
    "47_linden_tryst": "A young man waits under a linden tree by moonlight",
    "48_girl_and_father": "A young girl with her old father and a young student in a lamplit room",
    "49_lezhnev_parting": "On a grey day Lezhnev bids farewell to Rudin beside the tarantass that will take him abroad",
    "50_volyntsev_enters": "Volyntsev, gloomy, comes into the room where Lezhnev paces and his sister listens",
    "51_natalya_morning": "Natalya, half dressed, sits at her little piano on Sunday morning, resting her head on the keys",
    "52_garden_after_rain": "In the garden after the rain Natalya and Rudin walk together under a clearing sky",
    "53_natalya_flushed": "Natalya, flushed and bright-eyed, listens to Rudin in the garden by a bench",
    "54_rudin_calls_after": "Rudin lifts his hand and calls after the retreating Natalya in the garden",
    "55_natalya_alone": "Natalya alone in the garden alley, shaken by the conversation",
    "57_dinner_awry": "At dinner Natalya sits pale, Volyntsev glum, Rudin and Pigasov across the table",
    "58_pigasov_hero": "Pigasov, the hero of the evening, makes Darya Mikhailovna laugh while Rudin yields the field",
    "59_arbour_night": "Rudin and Natalya meet by night in the lilac arbour under the stars",
    "61_volyntsev_gloomy": "Volyntsev sits dejected on the sofa while his sister bends over him",
    "62_rudin_visits_volyntsev": "Rudin comes to Volyntsev, who stands stiffly in the middle of the room",
    "63_volyntsev_strain": "Volyntsev, arms folded, strains to master himself before Rudin",
    "64_alexandra_volyntsev": "Alexandra Pavlovna comes in to Volyntsev on the sofa after the visit",
    "65_rudin_drives_home": "Rudin drives home by moonlight in a droshky, bowed in thought",
    "66_note_from_maid": "Rudin by candlelight reads the note a maid has brought him",
    "67_pond_morning": "A grey morning at Avdyukhin’s Pond: willows, an old dam and still water",
    "68_natalya_masha": "Natalya hurries toward the pond, her maid Masha scarcely able to keep up",
    "69_meeting_pond": "Natalya and Rudin meet face to face on the dam at Avdyukhin’s Pond",
    "70_natalya_weeps": "Natalya hides her face in her hands and weeps at the pond while Rudin comes close",
    "71_rudin_implores": "Rudin implores Natalya, who has turned from him, by the grey water",
    "72_rudin_on_dam": "Rudin stands alone on the dam; Lezhnev drives off on his droshky",
    "73_volyntsev_lezhnev_balcony": "Volyntsev and Lezhnev meet on Lezhnev’s balcony, the stout man in his chair",
    "74_letter_reading": "Lezhnev reads a letter aloud on the balcony while Volyntsev and Alexandra Pavlovna listen",
    "75_balcony_talk": "Alexandra Pavlovna questions Lezhnev on the balcony",
    "76_lezhnev_runs": "Lezhnev runs out hatless through the garden, Alexandra Pavlovna looking after him",
    "77_rudin_locked": "Rudin sits locked in his room at the table with a sheet of paper before him",
    "78_darya_receives": "Darya Mikhailovna receives Rudin graciously in the drawing-room, Pandalevsky behind him",
    "79_rudin_leaves_room": "Rudin goes out of the room, a trunk and a sheet of paper behind him",
    "80_packing": "Rudin packs his things while the footman waits",
    "81_departure": "At dusk Rudin’s tarantass stands at the door; Basistov and Rudin say goodbye",
    "82_basistov_farewell": "Basistov presses Rudin’s hand by the tarantass in the dusk",
    "83_natalya_letter": "Natalya reads Rudin’s letter by candlelight, head bowed",
    "84_natalya_letter_again": "Natalya sits motionless with Rudin’s letter in her lap",
    "85_burn_letter": "Natalya burns Rudin’s letter in the candle flame",
    "86_darya_natalya": "Darya Mikhailovna questions Natalya in the study, looking closely into her eyes",
    "87_volyntsev_dinner": "Volyntsev and his sister dine at Darya Mikhailovna’s, Natalya silent among the others",
    "88_natalya_alone_night": "Natalya alone at night by the moonlit window, in her first sorrow",
    "89_balcony_baby": "Two years later Alexandra Pavlovna sits on the balcony while a nurse carries her baby",
    "90_pigasov_balcony": "The grey, bitter Pigasov chatters on the balcony beside Alexandra Pavlovna",
    "91_lezhnev_arrives": "Lezhnev drives up to the house in the dusk, bringing Basistov with him",
    "92_alexandra_letter": "Alexandra Pavlovna reads her brother’s letter while Pigasov looks on",
    "93_basistov_talks": "Basistov speaks warmly of Rudin to Alexandra Pavlovna and Lezhnev",
    "94_pigasov_anecdote": "Pigasov tells his anecdote at table to Alexandra Pavlovna, Lezhnev and Basistov",
    "95_toast": "Lezhnev, glass raised, proposes a toast to Rudin; Basistov answers with his own",
    "96_alexandra_misha": "Alexandra Pavlovna and her husband talk by the lamp",
    "97_rudin_road": "Rudin travels in a jolting cart along an empty road under a grey sky",
    "98_post_station": "At the posting station Rudin argues with the old keeper over horses",
    "99_post_station_argument": "Rudin and the keeper at the table in the bare posting-station room",
    "100_hotel_arrival": "An autumn rain: Lezhnev’s carriage stops before the provincial hotel and a footman runs to the door",
    "101_hotel_servant": "A hotel servant brings Lezhnev word that a gentleman is in the next room",
    "102_hotel_dinner": "Lezhnev and Rudin dine together in the hotel room by lamplight",
    "103_hotel_talk": "Rudin tells Lezhnev the story of his years in the lamplit hotel room",
    "104_hotel_drinks": "Rudin and Lezhnev raise their glasses",
    "105_hotel_lecture": "Rudin, speaking with his old fire, tells of his lectures to Lezhnev",
    "107_hotel_sad": "Rudin sits bowed, Lezhnev opposite, in the quiet hotel room",
    "109_hotel_song": "The two old friends sing the student song together, notes drifting over them",
    "110_hotel_farewell": "Rudin and Lezhnev in the hotel room, their last conversation by lamplight",
    "112_barricade": "June 1848: on the top of a Paris barricade stands a tall grey-haired man in an old frock coat with a red flag",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({"112_barricade": [[0.5, 0.45], [0.5, 0.7], [0.72, 0.4]], "59_arbour_night": [[0.45, 0.65], [0.6, 0.6], [0.2, 0.7]], "70_natalya_weeps": [[0.45, 0.6], [0.7, 0.6], [0.3, 0.7]],
              "85_burn_letter": [[0.5, 0.7], [0.4, 0.45], [0.7, 0.7]], "01_field_walk": [[0.48, 0.7], [0.25, 0.4], [0.75, 0.55]], "17_rudin_enters": [[0.62, 0.6], [0.3, 0.6], [0.8, 0.55]]})
CANDLE = ["15_waiting_dinner", "17_rudin_enters", "18_rudin_pigasov", "19_salon_listening", "20_tocqueville", "21_rudin_vanity", "22_write_phrase", "23_window_night", "24_pandalevsky_bedroom",
          "32_salon_evening", "33_lezhnev_alexandra", "34_lezhnev_walks", "38_love_talk", "39_natalya_night_room", "42_lezhnev_pacing", "43_pokorsky_circle", "44_student_eloquent",
          "48_girl_and_father", "50_volyntsev_enters", "57_dinner_awry", "58_pigasov_hero", "66_note_from_maid", "83_natalya_letter", "84_natalya_letter_again", "85_burn_letter",
          "87_volyntsev_dinner", "88_natalya_alone_night", "94_pigasov_anecdote", "95_toast", "96_alexandra_misha", "101_hotel_servant", "102_hotel_dinner", "103_hotel_talk",
          "104_hotel_drinks", "105_hotel_lecture", "107_hotel_sad", "109_hotel_song", "110_hotel_farewell", "59_arbour_night"]
FX = {n: "flicker" for n in CANDLE}
FX.update({"100_hotel_arrival": "rain", "52_garden_after_rain": "rain", "112_barricade": "flicker"})
FX.pop("59_arbour_night", None)

SRC_EN = ("Russian text from ru.wikisource.org (after ilibrary.ru: the final text of the novel with the 1860 epilogue, including the barricade scene), compared word for word with az.lib.ru; "
          "about thirty scan errors of the Wikisource copy were restored from the other copy and the context (each restores a word; none removes one), two verse passages that the Wikisource "
          "text sets as poem blocks (Aibulat in chapter VIII, Pushkin in chapter XI) were put back, and the Epilogue is numbered XIII here, in the order of the chapters. "
          "The English translation was made for this edition, paragraph for paragraph; French and German phrases are left as written and explained in the notes.")
SRC_RU = ("Текст из русской Викитеки (по ilibrary.ru: окончательный текст романа с эпилогом 1860 года, со сценой на баррикаде), сверенный слово в слово с az.lib.ru; "
          "около тридцати ошибок распознавания викитечного текста исправлены по второй копии и по смыслу (каждая правка восстанавливает слово, ни одно не удалено), "
          "два стихотворных места, которые в Викитеке набраны как стихи (Айбулат в VIII главе, Пушкин в XI), возвращены на место, а Эпилог пронумерован здесь XIII, по порядку глав. "
          "Английский перевод сделан для этого издания, абзац за абзацем; французские и немецкие фразы оставлены как в оригинале и объяснены в примечаниях.")

rows = json.load(open("Rudin_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_field_walk", "II": "08_lasunskaya_house", "III": "17_rudin_enters", "IV": "25_rudin_study", "V": "29_natalya_portrait", "VI": "37_natalya_embroidery", "VII": "52_garden_after_rain",
       "VIII": "62_rudin_visits_volyntsev", "IX": "69_meeting_pond", "X": "74_letter_reading", "XI": "81_departure", "XII": "89_balcony_baby", "XIII": "102_hotel_dinner"}
FIGS = [fig("07_basistov_children", "Basistov and the boys", "Басистов и мальчики"), fig("10_pigasov_portrait", "Afrikan Semyonych Pigasov", "Африкан Семёныч Пигасов"),
        fig("20_tocqueville", "The French pamphlet", "Французская брошюра"), fig("23_window_night", "At the open window", "У открытого окна"),
        fig("33_lezhnev_alexandra", "Lezhnev and Alexandra Pavlovna", "Лежнев и Александра Павловна"), fig("43_pokorsky_circle", "Pokorsky’s circle", "Кружок Покорского"),
        fig("47_linden_tryst", "The linden", "Липа"), fig("59_arbour_night", "The arbour", "Беседка"), fig("70_natalya_weeps", "At Avdyukhin’s Pond", "У Авдюхина пруда"),
        fig("78_darya_receives", "Darya Mikhailovna and Rudin", "Дарья Михайловна и Рудин"), fig("85_burn_letter", "The letter in the flame", "Письмо в пламени"),
        fig("94_pigasov_anecdote", "Pigasov’s anecdote", "Анекдот Пигасова"), fig("98_post_station", "The posting station", "Почтовая станция"),
        fig("104_hotel_drinks", "Two old friends", "Два старых друга"), fig("112_barricade", "The barricade", "Баррикада")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

gl = []
SKIP = {"rentrons", "quel dommage", "cher", "monsieur lezhnev", "beethoven", "messieurs et mesdames", "mlle"}
for l in open("glossary_all.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        if a.lower() not in SKIP and a:
            gl.append([a, b])

EP = [("I", "II", "08_lasunskaya_house", "The House of Lasunskaya", "Дом Ласунской",
       "A summer morning in the rye, a sick woman, a quarrel with a neighbour; then the great house, the sour Pigasov, the baron who does not come, and a stranger announced at the door.",
       "Летнее утро во ржи, больная в избе, разговор с соседом; потом большой дом, желчный Пигасов, барон, который не приезжает, и незнакомец, о котором докладывает лакей."),
      ("III", "IV", "17_rudin_enters", "Rudin Arrives", "Появление Рудина",
       "A tall, swarthy stranger enters the drawing-room and, within an evening, conquers it. Next morning Darya Mikhailovna makes him her confidant, and Lezhnev comes to settle business.",
       "Высокий смуглый незнакомец входит в гостиную и за один вечер покоряет её. Наутро Дарья Михайловна делает его своим наперсником, а Лежнев приезжает по делу."),
      ("V", "VI", "37_natalya_embroidery", "Natalya and Lezhnev’s Story", "Наталья и рассказ Лежнева",
       "Natalya, seventeen and silent, begins to listen to Rudin; Lezhnev tells Alexandra Pavlovna what he knows of Rudin, from the student circle in Moscow to their parting abroad.",
       "Семнадцатилетняя молчаливая Наталья начинает слушать Рудина; Лежнев рассказывает Александре Павловне всё, что знает о Рудине: от московского студенческого кружка до разлуки за границей."),
      ("VII", "IX", "59_arbour_night", "The Arbour and the Pond", "Беседка и пруд",
       "A walk in the garden after rain, a meeting in the lilac arbour, Volyntsev’s bitter visit from Rudin, and the early morning at Avdyukhin’s Pond.",
       "Прогулка по саду после дождя, свидание в сиреневой беседке, горький визит Рудина к Волынцеву и раннее утро у Авдюхина пруда."),
      ("X", "XII", "83_natalya_letter", "The Letter and the Road", "Письмо и дорога",
       "Lezhnev reads Rudin’s letter, Rudin takes leave of the house, and Natalya reads his last words to her. Two years later, on a balcony and on a country road, we learn what became of them.",
       "Лежнев читает письмо Рудина, Рудин прощается с домом, а Наталья читает его прощальные слова. Два года спустя, на балконе и на просёлочной дороге, мы узнаём, что стало с ними."),
      ("XIII", "XIII", "112_barricade", "Epilogue", "Эпилог",
       "Years later two old friends meet in a provincial hotel, and the story ends on a Paris barricade in June 1848.",
       "Годы спустя двое старых друзей встречаются в губернской гостинице, и повесть кончается на парижской баррикаде в июне 1848 года.")]

B = {
    "slug": "rudin", "prefix": "Rudin", "lang": "en", "title": "Rudin", "author": "Ivan Turgenev", "author_ru": "Иван Тургенев", "year": 1856, "title_original": "Рудин",
    "publication_note": "written in 1855 and first published in 1856 in the magazine «Современник»; revised for later editions, with the barricade scene added to the Epilogue in 1860",
    "source_note": SRC_EN, "translated_from": "the Russian original", "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": FIGS, "scenes": scenes, "art_alt": ALT, "focus": FOCUS, "fx": FX,
    "glossary": gl, "thumb_art": "112_barricade", "thumb_position": "50% 40%", "thumb_sub": "A NOVEL<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#141a28", "#2a3248"],
    "summary": "A brilliant, restless talker arrives at a country house and wakens the heart of a silent girl, but cannot act on his own words. Turgenev’s first novel: a portrait of the idealist who inspires everyone and builds nothing.",
    "site_description": "On a summer morning a young widow walks to a village; at the great house of Darya Mikhailovna Lasunskaya the guests wait for a baron who does not come. Instead a stranger is announced: Dmitri Nikolaich Rudin, tall, swarthy, a brilliant talker. In an evening he conquers the drawing-room, to the despair of the sour Pigasov; in a summer he wakens the heart of the lady’s silent daughter Natalya, and in an hour he fails her. Beside him stand the blunt landowner Volyntsev, who loves Natalya, and his sworn friend Lezhnev, who knew Rudin as a student and tells his story with love and anger. Turgenev’s first novel (1856, with the 1860 epilogue) is the original portrait of the ‘superfluous man’ as a gifted idealist.",
    "tags": ["Turgenev", "Ivan Turgenev", "Rudin", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "superfluous man", "public domain", "English audiobook"],
    "hashtags": "#Turgenev #Rudin #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [{"title": t, "from_part": a, "to_part": b, "thumb_art": art, "blurb": bl, "title_ru": tr, "blurb_ru": blr} for a, b, art, t, tr, bl, blr in EP],
    "ru": {
        "title": "Рудин", "author": "Иван Тургенев", "names": dict(zip(K, RU)),
        "note": "Роман 1856 года (окончательный текст с эпилогом 1860 года). Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Летним утром молодая вдова идёт в деревню; в большом доме Дарьи Михайловны Ласунской гости ждут барона, который не приезжает. Вместо него докладывают о незнакомце: Дмитрий Николаич Рудин, высокий, смуглый, блестящий говорун. За один вечер он покоряет гостиную, к отчаянию желчного Пигасова; за одно лето он пробуждает сердце молчаливой дочери хозяйки, Натальи, а за один час обманывает её надежды. Рядом с ним прямодушный помещик Волынцев, который любит Наталью, и его закадычный друг Лежнев, знавший Рудина студентом и рассказывающий о нём с любовью и гневом. Первый роман Тургенева (1856, с эпилогом 1860 года) — оригинальный портрет «лишнего человека» как одарённого идеалиста.",
        "thumb_sub": "РОМАН<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Тургенев #Рудин #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Тургенев", "Иван Тургенев", "Рудин", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "роман", "лишний человек", "слушать книгу"]},
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures,", len(gl), "glossary entries")

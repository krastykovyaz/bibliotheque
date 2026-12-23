#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py from scenes_plan.json / plan.py); picture names and alt texts from art_brief.json."""
import json, re

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII"]
EN = ["The Return to Roulettenburg", "The First Stakes", "Blanche and the Englishman", "The Way of the Germans", "Polina’s Whim", "Jawohl!", "The Frenchman’s Visit", "Mr. Astley Speaks",
      "Babushka Arrives", "Babushka at the Roulette", "Twelve Thousand Gulden", "Babushka Loses", "Babushka Departs", "The Night at the Tables", "Two Hundred Thousand Francs", "Paris", "Tomorrow, Tomorrow"]
RU = ["Возвращение в Рулетенбург", "Первые ставки", "Бланш и англичанин", "Немецкий способ", "Каприз Полины", "Jawohl!", "Визит француза", "Мистер Астлей говорит",
      "Бабушка приехала", "Бабушка у рулетки", "Двенадцать тысяч флоринов", "Бабушка проигрывается", "Отъезд бабушки", "Ночь за игорным столом", "Двести тысяч франков", "Париж", "Завтра, завтра"]
ART = {"I": "01_hotel_arrival", "II": "12_roulette_wheel_croupier", "III": "18_blanche_carriage", "IV": "23_german_farm", "V": "24_park_lake_polina", "VI": "31_bow_to_baroness",
       "VII": "38_desgrieux_visit", "VIII": "43_cafe_coffee", "IX": "47_porch_babushka_chair", "X": "58_chair_avenue_procession", "XI": "67_babushka_beaming", "XII": "78_red_lost",
       "XIII": "99_babushka_summons", "XIV": "101_desgrieux_letter", "XV": "115_morning_money_thrown", "XVI": "126_wedding", "XVII": "132_astley_meets_alexei"}

brief = json.load(open("art_brief.json", encoding="utf-8"))
ALT = {n: re.sub(r"\s+", " ", v["desc"].split(";")[0].strip())[:240].rstrip(".") for n, v in brief.items()}
D = [[0.5, 0.58], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FX = {"30_alexei_alone_thinking": "rain", "89_alexei_lying_room": "flicker", "91_alexei_writes": "flicker", "101_desgrieux_letter": "flicker", "102_polina_asks_money": "flicker",
      "111_polina_on_sofa": "flicker", "113_polina_hysterics": "flicker", "114_going_away": "flicker", "15_supper_polina": "flicker", "05_dinner_outburst": "flicker",
      "06_dinner_outburst": "flicker", "21_dinner_telegram": "flicker", "10_kursaal_exterior": "flicker", "105_kursaal_night": "flicker", "110_dark_avenue_run": "flicker",
      "137_homburg_last_night": "flicker", "130_baden_roulette_night": "flicker", "129_baden_valet": "flicker", "50_babushka_enters_suite": "flicker", "88_babushka_polina_talk": "flicker"}
FX = {k: v for k, v in FX.items() if k in ALT}

rows = json.load(open("The_Gambler_voice_script.json", encoding="utf-8"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


FIGS = [fig("03_cavalcade", "A cavalcade in the park", "Кавалькада в парке"), fig("06_dinner_outburst", "The dinner at the table d’hôte", "Обед за табльдотом"),
        fig("09_schlangenberg_cliff", "The Schlangenberg", "На Шлангенберге"), fig("10_kursaal_exterior", "The Kursaal", "Воксал"), fig("14_first_stakes", "The first stakes", "Первые ставки"),
        fig("15_supper_polina", "Polina at supper", "Полина за ужином"), fig("19_astley_bench", "Mr. Astley", "Мистер Астлей"), fig("29_baroness_promenade", "The baron and the baroness", "Барон и баронесса"),
        fig("33_general_suite", "The General’s rooms", "Номер генерала"), fig("41_polina_note", "Polina’s note", "Записка Полины"), fig("50_babushka_enters_suite", "Babushka is carried in", "Бабушку вносят"),
        fig("55_rooms_inspection", "The new apartment", "Новое помещение"), fig("60_babushka_hall_gaze", "Babushka in the gaming hall", "Бабушка в игорной зале"),
        fig("64_zero_comes_up", "Zéro", "Зеро"), fig("74_conclave_study", "The conclave", "Конклав"), fig("81_avenue_meeting_company", "A meeting on the avenue", "Встреча на аллее"),
        fig("88_babushka_polina_talk", "Babushka and Polina", "Бабушка и Полина"), fig("93_poles_babushka", "The little Poles", "Полячки"), fig("100_station_babushka", "The station", "На вокзале"),
        fig("106_gold_rolls", "The rolls of gold", "Свёртки с золотом"), fig("111_polina_on_sofa", "Polina on the sofa", "Полина на диване"), fig("119_blanche_in_bed", "Mademoiselle Blanche", "Mademoiselle Blanche"),
        fig("125_walking_general_paris", "Walking the General", "Прогулка с генералом"), fig("129_baden_valet", "The valet in Baden", "Лакей в Бадене"), fig("135_astley_reveals", "“She sent me”", "«Она поручила мне»"),
        fig("137_homburg_last_night", "Tomorrow, tomorrow", "Завтра, завтра")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

SRC_EN = ("Russian text from ru.wikisource.org (checked there against the Collected Works in ten volumes, Moscow, 1957), compared word for word with az.lib.ru; ten words in the last chapter that were "
          "scanned with a Latin p instead of a Cyrillic р were corrected, and the editors’ footnotes were left out. Dostoevsky’s chapters are numbered 1-17; their titles were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph; French, German and Latin phrases are kept as the author wrote them and explained in the glossary.")
SRC_RU = ("Текст из русской Викитеки (сверен там с Собранием сочинений в десяти томах, М., 1957), сверенный слово в слово с az.lib.ru; в последней главе исправлены десять слов, "
          "распознанных с латинской буквой p вместо русской р; примечания издателей опущены. Главы у Достоевского пронумерованы 1-17; названия глав сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем; французские, немецкие и латинские фразы сохранены как у автора и объяснены в словаре.")

B = {
    "slug": "the-gambler", "prefix": "The_Gambler", "lang": "en",
    "title": "The Gambler", "subtitle": "From the Notes of a Young Man", "author": "Fyodor Dostoevsky", "author_ru": "Фёдор Достоевский", "year": 1866,
    "title_original": "Игрок. Из записок молодого человека",
    "publication_note": "written in October 1866 in twenty-six days, dictated to the stenographer Anna Snitkina (Dostoevsky’s future wife) to meet a publisher’s deadline; first printed in the Collected Works of F. M. Dostoevsky (Stellovsky, St Petersburg, 1866, vol. 3)",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": FIGS, "scenes": scenes, "art_alt": ALT, "focus": FOCUS, "fx": FX,
    "glossary": [
        ["Roulettenburg", "the invented German spa town of the novel, drawn from the gambling resorts of Wiesbaden, Baden-Baden and Bad Homburg, where the author himself gambled in the 1860s."],
        ["Kursaal (воксал)", "the spa’s assembly building with the gaming rooms. The Russian calls it «воксал», from the English Vauxhall."],
        ["zéro", "the green single zero pocket of the wheel. A stake on a number pays thirty-five to one; when the ball falls on zero the bank takes everything staked on the other chances."],
        ["rouge / noir", "red and black: an even-money stake on the colour. Les chances simples also include pair / impair (even / odd) and manque / passe (1-18 / 19-36)."],
        ["manque, passe", "the low numbers 1-18 and the high numbers 19-36, an even-money stake; Alexei has a superstition for passe."],
        ["trente et quarante", "a card game played at its own table, with a larger stake and a more aristocratic crowd than the roulette; red and black again."],
        ["croupier", "the table-dealer who spins the wheel, calls the numbers and rakes in or pays out the stakes (‘Faites le jeu, messieurs’, ‘Rien ne va plus’, ‘Les trois derniers coups’)."],
        ["faites le jeu / rien ne va plus", "French calls of the croupier: ‘place your stakes’ and ‘no more bets’."],
        ["gulden, florin", "the South German currency of the spa; a gulden or florin was worth roughly two francs. The Russian text says both «гульден» and «флорин»."],
        ["thaler, friedrich d’or, louis d’or", "coins used at the tables: a silver thaler, the Prussian gold friedrich d’or (five thalers, about twelve gulden) and the French gold louis d’or (20 francs)."],
        ["table d’hôte", "the hotel’s common dinner table with a fixed meal, where Alexei insults the Frenchman."],
        ["outchitel (учитель)", "‘tutor’: what Alexei is in the General’s household; Mademoiselle Blanche and Des Grieux call him «mon outchitel» with a Parisian accent."],
        ["Babushka", "the Russian word for ‘grandmother’. The General’s rich old aunt, Antonida Vasilyevna Tarasevicheva, is called so by all, and her arrival in Roulettenburg changes the story."],
        ["Schlangenberg", "a hill with a lookout near the spa. The name means ‘snake mountain’; Alexei says he would leap from it at Polina’s word."],
        ["jawohl", "German ‘yes, indeed’: the word Alexei shouts at the Baron, to mock the Berliners’ habit of repeating it."],
        ["versts, roubles", "a verst is an old Russian measure of about a kilometre; a rouble was about four francs. The General’s debts and Babushka’s fortune are counted in them."]],
    "thumb_art": "12_roulette_wheel_croupier", "thumb_position": "50% 60%", "thumb_sub": "A NOVEL<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#0e1a14", "#16301f"],
    "summary": "A young Russian tutor in a German gambling town loves a proud woman, serves a ruined General, and is swept into the roulette fever when a rich old aunt arrives and stakes her whole fortune. A novel about passion, money and self-destruction. It deals with gambling addiction.",
    "site_description": "Alexei Ivanovich, a young Russian tutor, comes back to the German spa of Roulettenburg, where the family he serves, a General deeply in debt, waits for a telegram announcing the death of a rich old aunt. He is in love with the General’s proud stepdaughter Polina, who sends him to the roulette table with her money; around them circle the Frenchman Des Grieux, the cunning Mademoiselle Blanche and the silent Englishman Mr. Astley. Then Babushka arrives in person, alive and imperious, and the family’s hopes are thrown on the wheel. Dostoevsky, in debt himself, wrote the novel in twenty-six days while the stenographer who would become his wife took it down. Gambling and money are the novel’s subject, and Alexei’s own descent into the passion for play, told in his own feverish voice, is its centre. Note: the story is about gambling addiction.",
    "tags": ["Dostoevsky", "Fyodor Dostoevsky", "The Gambler", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "roulette", "public domain", "English audiobook"],
    "hashtags": "#Dostoevsky #TheGambler #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "The Return to Roulettenburg", "from_part": "I", "to_part": "III", "thumb_art": "05_dinner_outburst" if False else "06_dinner_outburst",
         "blurb": "Alexei comes back to the General’s family in Roulettenburg, quarrels at dinner, receives Polina’s commission and sits down at the roulette table for the first time.",
         "title_ru": "Возвращение в Рулетенбург", "blurb_ru": "Алексей Иванович возвращается к семье генерала в Рулетенбург, ссорится за обедом, получает поручение от Полины и впервые садится за рулетку."},
        {"title": "Polina’s Whim", "from_part": "IV", "to_part": "VI", "thumb_art": "31_bow_to_baroness",
         "blurb": "A hot argument about Germans and Russians, Polina’s wild order, and the bow to the baroness that costs Alexei his place.",
         "title_ru": "Каприз Полины", "blurb_ru": "Горячий спор о немцах и русских, дикое поручение Полины и поклон баронессе, стоивший Алексею Ивановичу места."},
        {"title": "Babushka Arrives", "from_part": "VII", "to_part": "IX", "thumb_art": "47_porch_babushka_chair",
         "blurb": "Des Grieux demands an apology, Mr. Astley speaks of Blanche and the General’s hopes, and then the rich aunt, supposed dead, is carried up the hotel steps.",
         "title_ru": "Приезд бабушки", "blurb_ru": "Де-Грие требует извинений, мистер Астлей рассказывает о Бланш и надеждах генерала, а потом по ступеням отеля вносят богатую тётку, которую считали умирающей."},
        {"title": "Babushka at the Roulette", "from_part": "X", "to_part": "XI", "thumb_art": "58_chair_avenue_procession",
         "blurb": "Babushka demands to be taken to the tables, stakes on zero and wins twelve thousand gulden, and the family closes round her in panic.",
         "title_ru": "Бабушка у рулетки", "blurb_ru": "Бабушка требует отвезти её к рулетке, ставит на зеро и выигрывает двенадцать тысяч флоринов, а родственники в панике смыкаются вокруг неё."},
        {"title": "Babushka Loses Everything", "from_part": "XII", "to_part": "XIII", "thumb_art": "78_red_lost",
         "blurb": "The second day at the tables ends in ruin, Babushka tells Polina what she thinks of her family, and the household falls to pieces.",
         "title_ru": "Бабушка проигрывает всё", "blurb_ru": "Второй день у рулетки кончается разорением, бабушка высказывает Полине всё, что думает о семье, и дом рушится."},
        {"title": "The Night at the Tables", "from_part": "XIV", "to_part": "XV", "thumb_art": "108_trente_et_quarante",
         "blurb": "Polina needs fifty thousand francs, and Alexei goes to the Kursaal that night and wins two hundred thousand, with consequences for them both.",
         "title_ru": "Ночь за игорным столом", "blurb_ru": "Полине нужны пятьдесят тысяч франков; Алексей Иванович идёт ночью в воксал и выигрывает двести тысяч, и для обоих это обернётся бедой."},
        {"title": "Paris and Homburg", "from_part": "XVI", "to_part": "XVII", "thumb_art": "137_homburg_last_night",
         "blurb": "A month in Paris with Mademoiselle Blanche, the General’s wedding, and years later, Alexei the valet and player meets Mr. Astley in Homburg for a last conversation.",
         "title_ru": "Париж и Гомбург", "blurb_ru": "Месяц в Париже с Бланш, свадьба генерала и годы спустя встреча камердинера и игрока Алексея Ивановича с мистером Астлеем в Гомбурге."}],
    "ru": {
        "title": "Игрок", "subtitle": "Из записок молодого человека", "author": "Фёдор Достоевский", "names": dict(zip(K, RU)),
        "note": "Роман 1866 года. Издание для чтения с оригинальными иллюстрациями.", "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Молодой русский учитель Алексей Иванович возвращается в немецкий курортный городок Рулетенбург, где семья обедневшего генерала, у которого он служит, ждёт телеграммы о смерти богатой тётки. Он влюблён в гордую Полину, а она посылает его с её деньгами к рулетке; вокруг кружат француз Де-Грие, расчётливая мадемуазель Бланш и молчаливый англичанин мистер Астлей. Потом приезжает сама бабушка, живая и властная, и надежды семьи ставятся на зеро. Достоевский сам был в долгах и написал роман за двадцать шесть дней, а будущая жена, стенографистка, записывала. Игра и деньги составляют предмет романа, а срыв самого Алексея Ивановича в страсть к игре, рассказанный его лихорадочным голосом, его центр. Внимание: в романе речь идёт об игорной зависимости.",
        "thumb_sub": "РОМАН<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Достоевский #Игрок #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Достоевский", "Фёдор Достоевский", "Игрок", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "роман", "рулетка", "слушать книгу"]},
}
used = {s["art"] for s in scenes}
assert used == set(ALT), (used ^ set(ALT))
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used and {e["thumb_art"] for e in B["episodes"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")

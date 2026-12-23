#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py; alt texts from art_alt.json."""
import json
from make_art import NAMES

K = ["I.1", "I.2", "I.3", "I.4", "I.5", "I.6", "I.7", "I.8", "I.9", "I.10", "I.11", "II.1", "II.2", "II.3", "II.4", "II.5", "II.6", "II.7", "II.8", "II.9", "II.10"]
EN = ["A Sick, Spiteful Man", "Not Even an Insect", "The Mouse and the Wall", "The Pleasure of Toothache", "The Fruit of Consciousness", "Laziness", "Advantages",
      "Caprice and Free Will", "The Ant-Hill", "The Crystal Palace", "Long Live the Underground", "The Officer", "Dreams", "The Farewell Dinner Is Arranged", "The Hôtel de Paris",
      "The Chase", "Liza", "The Sermon", "Apollon", "Liza Comes", "The Crumpled Note"]
RU = ["Больной и злой человек", "Даже не насекомое", "Мышь и стена", "Наслаждение зубной болью", "Плод сознания", "Лень", "Выгоды", "Каприз и свободная воля", "Муравейник",
      "Хрустальный дворец", "Да здравствует подполье", "Офицер", "Мечты", "Прощальный обед", "Hôtel de Paris", "Погоня", "Лиза", "Проповедь", "Аполлон", "Лиза приходит", "Смятая бумажка"]

ALT = json.load(open("art_alt.json", encoding="utf-8"))
for k, v in ALT.items():
    if len(v) >= 299:
        v = v.rsplit(" ", 1)[0]
    ALT[k] = v.rstrip(" ,;:") + ("" if v.endswith(".") else ".")
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_garret_fog": [[0.5, 0.6], [0.28, 0.45], [0.72, 0.6]], "07_mouse_hole": [[0.5, 0.7], [0.3, 0.55], [0.7, 0.8]], "26_crystal_palace": [[0.5, 0.45], [0.2, 0.8], [0.8, 0.6]],
    "28_forty_years_cellar": [[0.5, 0.65], [0.2, 0.2], [0.8, 0.5]], "30_yellow_snow_window": [[0.5, 0.5], [0.3, 0.7], [0.7, 0.4]], "37_nevsky_prospect": [[0.3, 0.65], [0.65, 0.6], [0.85, 0.7]],
    "49_dinner_table": [[0.5, 0.6], [0.25, 0.55], [0.8, 0.6]], "52_night_cab": [[0.4, 0.65], [0.7, 0.6], [0.2, 0.5]], "73_snowy_yard_run": [[0.55, 0.7], [0.2, 0.55], [0.8, 0.45]],
})
SNOW = ["30_yellow_snow_window", "31_snow_street_lamp", "37_nevsky_prospect", "39_officer_steps_aside", "52_night_cab", "59_grave_in_mud", "73_snowy_yard_run", "56_coffin_cellar"]
FLICK = ["01_garret_fog", "05_shame_bed", "10_toothache", "11_armchair_dust", "28_forty_years_cellar", "29_writing_desk", "34_night_reading", "36_unsent_letter", "38_borrowing_antonych",
         "45_mirror_dressing", "54_dark_room_eyes", "55_liza_in_the_dark", "57_preaching_lamp", "60_liza_sobbing", "61_liza_letter", "62_letter_to_simonov", "63_waiting_for_liza",
         "65_apollon_portrait", "68_tea_silence", "69_the_tirade", "70_embrace", "71_behind_the_screen", "72_note_on_table", "47_empty_private_room", "49_dinner_table", "50_zverkov_toast"]
FX = {**{n: "snow" for n in SNOW}, **{n: "flicker" for n in FLICK}}

SRC_EN = ("Russian text from ru.wikisource.org («Записки из подполья», Collected Works), compared word for word with az.lib.ru (Collected Works in ten volumes, Moscow, 1957): the two agree "
          "except for the scanning slips of az.lib.ru (Latin letters inside Russian words, a few stray commas), so no correction to the text was needed. The editors’ French translations in "
          "the footnotes were left out; the author’s own note on the title, the epigraph from Nekrasov and the chapter numbers are kept as published (Part One, chapters 1-11; Part Two, chapters 1-10). "
          "The chapter titles were made for this edition. The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки («Записки из подполья», Полное собрание сочинений), сверенный слово в слово с az.lib.ru (Собрание сочинений в десяти томах, М., 1957): тексты совпадают, "
          "кроме опечаток распознавания в az.lib.ru (латинские буквы внутри русских слов, лишние запятые), поэтому исправлений не потребовалось. Переводы французских слов, сделанные "
          "составителями в сносках, опущены; примечание автора к заглавию, эпиграф из Некрасова и нумерация глав сохранены как в издании (часть первая, главы 1-11; часть вторая, главы 1-10). "
          "Названия глав сделаны для этого издания. Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("Notes_from_Underground_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I.1": "01_garret_fog", "I.2": "04_insect_shadow", "I.3": "06_man_and_wall", "I.4": "10_toothache", "I.5": "11_armchair_dust", "I.6": "13_toast_to_picture", "I.7": "14_golden_age_dream",
       "I.8": "19_piano_key", "I.9": "23_road_builder", "I.10": "26_crystal_palace", "I.11": "28_forty_years_cellar", "II.1": "31_snow_street_lamp", "II.2": "40_dream_hero", "II.3": "42_simonov_room",
       "II.4": "47_empty_private_room", "II.5": "52_night_cab", "II.6": "54_dark_room_eyes", "II.7": "57_preaching_lamp", "II.8": "62_letter_to_simonov", "II.9": "67_liza_in_the_doorway",
       "II.10": "71_behind_the_screen"}
FIGS = [fig("07_mouse_hole", "The mouse", "Мышь"), fig("09_twice_two", "Twice two is four", "Дважды два четыре"), fig("24_anthill", "The ant-hill", "Муравейник"),
        fig("27_fig_in_pocket", "The crystal palace and the hen-house", "Хрустальный дворец и курятник"), fig("35_tavern_billiards", "The officer in the tavern", "Офицер в трактире"),
        fig("39_officer_steps_aside", "On the Nevsky Prospect", "На Невском"), fig("49_dinner_table", "The farewell dinner", "Прощальный обед"), fig("51_pacing_the_wall", "Along the wall", "Вдоль стены"),
        fig("56_coffin_cellar", "The coffin from the Haymarket cellar", "Гроб из подвала на Сенной"), fig("59_grave_in_mud", "The grave in the mud", "Могила в грязи"),
        fig("65_apollon_portrait", "Apollon", "Аполлон"), fig("70_embrace", "Liza", "Лиза"), fig("73_snowy_yard_run", "After her", "Вслед за ней")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "notes-from-underground",
    "prefix": "Notes_from_Underground",
    "lang": "en",
    "title": "Notes from Underground",
    "author": "Fyodor Dostoevsky",
    "author_ru": "Фёдор Достоевский",
    "year": 1864,
    "title_original": "Записки из подполья",
    "publication_note": "published in 1864 in the journal «Эпоха» (nos. 1-2 and 4); Part One, «Underground», is the confession of a retired petty official; Part Two, «Apropos of the Wet Snow», tells the episode from his youth",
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
        ["the underground", "the narrator’s name for his hidden, embittered inner life: a mouse’s hole under the floor of society, from which he talks back to the world. Dostoevsky’s note on the title says that such a man must exist in the society of his time."],
        ["collegiate assessor", "a civil-service rank (eighth of fourteen in the Table of Ranks). The narrator was a petty official in a government office; he has since retired on a small inheritance."],
        ["twice two is four", "the narrator’s emblem of the iron laws of nature and mathematics, the stone wall that the ‘direct’ man respects and that he himself cannot bear."],
        ["the crystal palace", "the glass-and-iron Palace of the 1851 London exhibition, and in the Russian radical thought of the 1860s (Chernyshevsky’s novel What Is To Be Done?) the image of a reasonable, perfectly arranged future society, which the narrator refuses."],
        ["the beautiful and the lofty", "the stock phrase of 1840s idealism (after Schiller and German aesthetics); the narrator mocks it and, in his dreams, takes refuge in it."],
        ["Nekrasov", "Nikolai Nekrasov (1821-78); the epigraph is from his poem of 1845, “When from the dark of error’s night…”, about a man who redeems a fallen woman. The narrator’s dream of ‘saving’ Liza comes from it; the poem’s last two lines are quoted again in Part Two."],
        ["Ge’s picture", "the painter Nikolai Ge (1831-94), whose large canvas “The Last Supper” made a stir in 1863."],
        ["Cleopatra’s pins; Attila; Stenka Razin", "examples of refined or wild cruelty in history: Cleopatra, it was said, stuck golden pins into her slave girls; Attila, king of the Huns; Stenka Razin, the seventeenth-century Cossack rebel."],
        ["Silvio and the ‘Masquerade’", "Silvio is the avenger of Pushkin’s tale “The Shot”; the Unknown Man in Lermontov’s drama “Masquerade” also lives for revenge. The narrator sees that his own revenge is out of a book."],
        ["George Sand", "the French novelist whose heroines inspired the high-minded Russian romantics; ‘in a George Sandish way’ means with unspeakable nobility of feeling."],
        ["the Nevsky Prospect; the Haymarket", "the main avenue of St Petersburg, where the officer is met; the Haymarket (Sennaya) was the poorest, roughest quarter, with its cellars and taverns."],
        ["Hôtel de Paris", "a fashionable restaurant-hotel in the centre of the capital, where the farewell dinner is held."],
        ["souls", "the old way of counting serf-owners’ wealth: ‘three thousand souls’ means three thousand serf peasants (men)."],
        ["rouble, kopeck", "the Russian money; a rouble is a hundred kopecks. Seven roubles was a good dinner; the six roubles borrowed from Simonov are a large sum for the narrator."],
        ["vershok", "an old Russian measure, about 4.4 cm (1¾ inches). A man’s height was given in vershoks above two arshins (about 142 cm), so an officer ‘ten vershoks tall’ stands about six foot two; ‘six vershoks’ of water in a grave is about ten inches."],
        ["l’homme de la nature et de la vérité; aux animaux domestiques; droit de seigneur; point d’honneur; à la Napoléon", "French phrases the narrator uses, as the educated Russian of his day did: the man of nature and truth (Rousseau’s ideal); to the domestic animals; the lord’s right; a point of honour; in the manner of Napoleon (arms folded)."],
        ["Apollon", "the narrator’s servant, whom he hates and cannot do without; the name is that of the Greek god, which the narrator finds grotesque."]],
    "thumb_art": "30_yellow_snow_window",
    "thumb_position": "50% 55%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#1c1c24", "#0e0e12"],
    "summary": "A retired petty official, bitter and over-clever, shuts himself in his “underground” and tells us why. Then, in the wet snow of Petersburg, we see the episode that made him: a humiliating dinner and a young woman he could have saved.",
    "site_description": "Dostoevsky’s 1864 confession, the book that begins modern Russian fiction of the inner life. In Part One, “Underground”, a forty-year-old former clerk addresses an imaginary crowd of “gentlemen”: he is sick, spiteful, unattractive, and will not be reconciled with the stone wall of twice two is four, the crystal palace of the reasonable future, or his own good sense. In Part Two, “Apropos of the Wet Snow”, he goes back to the winter when he was twenty-four: a strutting officer who would not notice him, a farewell dinner for an old schoolfellow to which he forced himself and where he was humiliated, a night with a young woman named Liza, and his cruelty to the one person who offered him love.",
    "tags": ["Dostoevsky", "Fyodor Dostoevsky", "Notes from Underground", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "philosophical fiction", "public domain", "English audiobook"],
    "hashtags": "#Dostoevsky #NotesFromUnderground #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "The Sick Man and the Wall", "from_part": "I.1", "to_part": "I.6", "thumb_art": "07_mouse_hole",
         "blurb": "“I am a sick man… I am a spiteful man.” The underground man introduces himself to his imagined readers: consciousness as an illness, the mouse in its hole, the stone wall, the pleasure of a toothache.",
         "title_ru": "Больной человек и стена",
         "blurb_ru": "«Я человек больной… Я злой человек». Подпольный человек представляется воображаемым читателям: сознание как болезнь, мышь в норе, каменная стена, наслаждение зубной болью."},
        {"title": "Twice Two and the Crystal Palace", "from_part": "I.7", "to_part": "I.11", "thumb_art": "26_crystal_palace",
         "blurb": "Advantages, caprice and free will, the ant-hill and the crystal palace: the underground man argues with the gentlemen of reason and ends by arguing with himself.",
         "title_ru": "Дважды два и хрустальный дворец",
         "blurb_ru": "Выгоды, каприз и свободная воля, муравейник и хрустальный дворец: подпольный человек спорит с господами разума и кончает спором с самим собой."},
        {"title": "Apropos of the Wet Snow", "from_part": "II.1", "to_part": "II.2", "thumb_art": "39_officer_steps_aside",
         "blurb": "A winter long ago: the young clerk, the officer in the tavern, the Nevsky Prospect and the dreams that never end well.",
         "title_ru": "По поводу мокрого снега",
         "blurb_ru": "Давняя зима: молодой чиновник, офицер в трактире, Невский проспект и мечты, которые плохо кончаются."},
        {"title": "The Farewell Dinner", "from_part": "II.3", "to_part": "II.4", "thumb_art": "49_dinner_table",
         "blurb": "Zverkov is leaving for the provinces, and the underground man forces himself on the party. A dinner at the Hôtel de Paris.",
         "title_ru": "Прощальный обед",
         "blurb_ru": "Зверков уезжает служить в провинцию, и подпольный человек навязывается в компанию. Обед в Hôtel de Paris."},
        {"title": "Liza", "from_part": "II.5", "to_part": "II.7", "thumb_art": "55_liza_in_the_dark",
         "blurb": "After the dinner he chases the others through the snow, ends up in a brothel, and in the dark room talks to a girl called Liza as no one has ever talked to her.",
         "title_ru": "Лиза",
         "blurb_ru": "После обеда он гонится за компанией по снегу, оказывается в публичном доме и в тёмной комнате говорит с девушкой по имени Лиза так, как с ней никто никогда не говорил."},
        {"title": "Apollon and the Crumpled Note", "from_part": "II.8", "to_part": "II.10", "thumb_art": "70_embrace",
         "blurb": "Days of shame and fear that she will come; Apollon and the wages; then Liza does come, and the underground man does the worst he can.",
         "title_ru": "Аполлон и смятая бумажка",
         "blurb_ru": "Дни стыда и страха, что она придёт; Аполлон и жалованье; потом Лиза приходит, и подпольный человек делает худшее, что может."}],
    "ru": {
        "title": "Записки из подполья",
        "author": "Фёдор Достоевский",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1864 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Исповедь Достоевского 1864 года. В первой части, «Подполье», сорокалетний бывший чиновник обращается к воображаемой толпе «господ»: он болен, зол, непривлекателен и не желает мириться ни с каменной стеной «дважды два четыре», ни с хрустальным дворцом разумного будущего, ни со своим собственным здравым смыслом. Во второй части, «По поводу мокрого снега», он возвращается к зиме, когда ему было двадцать четыре: самодовольный офицер, который его не замечал, прощальный обед для старого школьного товарища, на который он навязался и где его унизили, ночь с девушкой по имени Лиза и его жестокость к единственному человеку, который предложил ему любовь.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Достоевский #Записки_из_подполья #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Достоевский", "Фёдор Достоевский", "Записки из подполья", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used <= set(NAMES) and used <= set(ALT) and used <= set(FOCUS), (used - set(NAMES), used - set(ALT))
assert set(B["art"].values()) <= set(NAMES) and set(FX) <= set(NAMES) and {f["art"] for f in B["figures"]} <= set(NAMES)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures used,", len(NAMES), "drawn,", len(B["figures"]), "figures")

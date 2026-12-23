#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py), picture texts/focus/fx from art_meta_*.json, the voice-script rows for the figures."""
import glob, json, re

K = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX".split()
EN = ["The Ladoga Steamer", "The Boy Postilion", "The Pigeons and the Gypsy", "The Nursemaid", "The Horse Fair", "The Flogging Match", "Among the Tatars", "The Missionaries",
      "The Fire of Talafa", "The Prince’s Horses", "The Magnetiser", "The Goblins", "Grusha", "The Fifty Thousand", "Evgenia Semyonovna", "Makary’s Fair", "The Night Bank",
      "Grusha’s Story", "The Caucasus", "The Monastery"]
RU = ["Пароход на Ладоге", "Мальчик-форейтор", "Голуби и цыган", "Нянька", "Конная ярмарка", "Порка по уговору", "У татар", "Миссионеры", "Огонь Талафы",
      "Княжеские лошади", "Магнетизёр", "Рожи на ножках", "Груша", "Пятьдесят тысяч", "Евгения Семёновна", "Ярмарка у Макария", "Ночь на берегу", "Рассказ Груши", "Кавказ", "Монастырь"]
ART = dict(zip(K, ["01b_monk_on_deck", "02d_precipice", "03a_pigeons_in_the_stable", "04d_the_nursemaid_and_the_goat", "05h_two_riders", "06b_savakirei", "07a_agashimolla_camp",
                   "08b_missionaries_in_yurt", "09c_fireworks", "10c_horse_lesson", "11b_the_glass_eater", "12d_the_goblins", "13e_the_boat", "14c_fifty_thousand", "15e_evgenia_semyonovna",
                   "16d_makarys_fair", "17a_grusha_in_the_dark", "18c_the_old_beekeeper", "19c_koisu_swim", "20h_ladoga_silence"]))
meta = []
for f in glob.glob("art_meta_*.json"):
    meta += json.load(open(f, encoding="utf-8"))
meta.sort(key=lambda m: (K.index(m["part"]), m["para"]))
scenes = json.load(open("scenes.json"))
rows = json.load(open("The_Enchanted_Wanderer_voice_script.json"))
T = json.load(open("translation_en.json", encoding="utf-8"))
W = lambda s: len(s.split())

# printed figures: a picture about every 1,000-1,500 words inside a chapter (the part's own picture is at its head)
FIGS = []
for k in K:
    ms = [m for m in meta if m["part"] == k]
    since, last = 0, 1
    for m in ms:
        w = sum(W(T[k][i]) for i in range(last - 1, m["para"] - 1))
        since += w
        last = m["para"]
        if m["para"] > 1 and since >= 1000 and m["name"] != ART[k]:
            FIGS.append({"part": k, "after": max(1, m["para"] - 1), "art": m["name"], "caption": m["caption"], "caption_ru": m["caption_ru"]}); since = 0

SRC_EN = ("Russian text from ru.wikisource.org (the text of N. Leskov, “Povesti. Rasskazy”, Moscow, Khudozhestvennaya literatura, 1973), compared word for word with az.lib.ru (the same edition). "
          "Where the Wikisource copy had scanning errors a word was restored from the other copy (about forty places: for instance «в сидении» → «в видении», «владыка» → «владыко», «лень» → «день»); "
          "the editors’ footnotes were left out. Leskov’s chapters are numbered 1-20; their titles were made for this edition. The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (по изданию: Н. Лесков. Повести. Рассказы. М., «Художественная литература», 1973), сверенный слово в слово с az.lib.ru (то же издание). "
          "Там, где в копии Викитеки были ошибки распознавания, слово восстановлено по второй копии (около сорока мест, например «в сидении» → «в видении», «владыка» → «владыко», «лень» → «день»); "
          "примечания составителей опущены. Главы у Лескова пронумерованы 1-20; названия глав сделаны для этого издания. Перевод на английский сделан для этого издания, абзац за абзацем.")
ep = lambda *a: dict(zip(("title", "from_part", "to_part", "thumb_art", "blurb", "title_ru", "blurb_ru"), a))
B = {
    "slug": "the-enchanted-wanderer",
    "prefix": "The_Enchanted_Wanderer",
    "lang": "en",
    "title": "The Enchanted Wanderer",
    "author": "Nikolai Leskov",
    "author_ru": "Николай Лесков",
    "year": 1873,
    "title_original": "Очарованный странник",
    "publication_note": "first published in 1873 in the magazine «Русский мир» under the title «Черноземный Телемак» (The Black-Earth Telemachus)",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": ART,
    "figures": FIGS,
    "scenes": scenes,
    "art_alt": {m["name"]: m["alt"] for m in meta},
    "focus": {m["name"]: m["focus"] for m in meta},
    "fx": {m["name"]: m["fx"] for m in meta if m.get("fx")},
    "glossary": [
        ["Ivan Severyanych Flyagin", "the wanderer. As a boy postilion he was nicknamed Golovan (‘big-head’), and his masters go on calling him Ivan Golovan; as a monk he is Father Izmail."],
        ["skaz", "Leskov’s manner here: the whole story is told aloud by Flyagin to his fellow-passengers, in his own speech, with its comic mistakes in learned and foreign words."],
        ["connoisseur", "Flyagin’s word (‘konesser’) for a man who knows horses: he is a horse-whisperer and judge of horseflesh."],
        ["Lake Ladoga, Valaam, Konevets, Korela", "the great lake north-east of St Petersburg, the two island monasteries on it and the poor old town on its shore where the steamer calls."],
        ["Metropolitan Filaret, St Sergius", "Filaret was Metropolitan of Moscow (d. 1867); St Sergius of Radonezh (14th century) is the great saint of Russian monasticism."],
        ["kolpak, kamilavka, cassock", "a monk’s black cap and robe; the novice wears a cassock (ryasa) and a cap but has not yet taken the monastic tonsure."],
        ["tarantass", "a long, springless Russian travelling carriage on poles, with a box seat for the driver."],
        ["remount officer", "an army officer who buys horses for the cavalry; Flyagin’s Prince is one."],
        ["Tatars, khan, felt tent", "the nomad horse-breeders of the Caspian steppe, ruled by khans and living in felt tents (kibitkas); they buy and sell horses at the fairs."],
        ["Natasha, Kolka", "the Tatars call every Russian woman Natasha and every Russian boy Kolka, so Flyagin’s Tatar wives and sons are all the Natashas and the Kolki."],
        ["Keremet", "the evil god of the Mordvins and Chuvash (Volga peoples), to whom they sacrificed."],
        ["gypsy chorus", "the singers and dancers who performed in the gentlemen’s taverns and houses; Grusha is the star of one."],
        ["magnetiser", "in the 19th century a hypnotist; Leskov’s ruined gentleman claims to cure drunkenness by ‘magnetism’."],
        ["rouble, banknote, ‘swan’", "the paper money of the time: the blue, the grey, the red notes, and the white hundred-rouble note, which Flyagin calls a swan."],
        ["Makary’s fair", "the great trading fair at Nizhny Novgorod on the Volga, held in the summer."],
        ["verst", "an old Russian measure of distance, about a kilometre."],
        ["Ilya Muromets", "the best-loved hero of Russian epic songs, a giant peasant warrior; the narrator compares Flyagin to him."]],
    "thumb_art": "01b_monk_on_deck",
    "thumb_position": "50% 60%",
    "thumb_sub": "A TALE<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#101826", "#0a0f1a"],
    "summary": "On a steamer on Lake Ladoga a giant monk tells his life: the horse-whisperer who was tamed by every kind of fate, enslaved by the Tatars on the steppe, loved a gypsy singer and was meant to pray for the people at last. Leskov’s great tale in the voice of the storyteller himself.",
    "site_description": "On a steamer crossing Lake Ladoga, a huge grey-haired man in a monk’s cassock joins the passengers’ talk and, asked about his life, begins to tell it: Ivan Severyanych Flyagin, once a serf coachman and a wonderful judge of horses. He was meant to die many times and never died; he killed a monk by accident as a boy, was hired as a nursemaid, fought a Tatar with whips on the steppe and lived ten years as a captive among the nomads, was the Prince’s horse-expert, and loved a gypsy singer, Grusha, with a love that cost them both everything. Told in Flyagin’s own voice, full of humour, folk faith and sudden tragedy, The Enchanted Wanderer (1873) is Leskov’s masterpiece and one of the most vivid stories in Russian literature. The story contains the death of a monk by a whip, a duel with whips on the steppe in which a man dies, and a suicide.",
    "tags": ["Leskov", "Nikolai Leskov", "The Enchanted Wanderer", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "public domain", "English audiobook"],
    "hashtags": "#Leskov #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        ep("The Monk and the Horse", "I", "III", "01b_monk_on_deck",
           "On a steamer crossing Lake Ladoga a giant monk tells why suicides are not lost, then the story of his own life begins: the horse-tamer, the boy postilion and the monk who was always to be killed.",
           "Монах и конь", "На пароходе по Ладоге богатырь-монах рассказывает о том, как молятся за самоубийц, а потом начинает историю собственной жизни: конюх, мальчик-форейтор и монах, которого ему суждено было погубить."),
        ep("The Nursemaid and the Fair", "IV", "V", "05h_two_riders",
           "Run away from his master, Flyagin is hired in Nikolayev as a nursemaid to a little girl; then an officer, a lady, and the horse fair beyond the Sura, where two Tatars quarrel over a mare.",
           "Нянька и ярмарка", "Беглый Флягин нанимается в Николаеве нянькой к маленькой девочке; потом офицер, барыня и конная ярмарка за Сурой, где два татарина спорят из-за кобылицы."),
        ep("Among the Tatars", "VI", "VIII", "07c_winter_prayer",
           "A flogging match on the steppe, a flight and a long captivity: Flyagin among the Tatar horse-breeders, with his wives, his sons and his crippled feet, until strangers from Russia arrive.",
           "У татар", "Порка по уговору в степи, бегство и долгий плен: Флягин среди татар-коневодов, с жёнами, детьми и больными ногами, пока не приезжают гости из России."),
        ep("The Way Home", "IX", "X", "09c_fireworks",
           "The fire of Talafa, the christening at the ice-hole, a confession to Father Ilya and the long road back to Russia; and a prince who buys horses.",
           "Дорога домой", "Огонь Талафы, крещение у проруби, исповедь у отца Ильи и долгая дорога домой; и князь, покупающий лошадей."),
        ep("The Magnetiser and the Gypsy", "XI", "XIII", "13e_the_boat",
           "A ruined gentleman who eats glass and swears to cure Flyagin of drink; a night of goblins; and a gypsy house where a young singer carries round the tray.",
           "Магнетизёр и цыганка", "Промотавшийся барин, который ест стекло и обещает вылечить Флягина от пьянства; ночь с бесами; и цыганский дом, где молодая певица обносит гостей подносом."),
        ep("Grusha and the Prince", "XIV", "XVII", "14c_fifty_thousand",
           "Fifty thousand roubles for Grusha, a prince who cannot love, a rival, a fair on the Volga and a night on the river bank.",
           "Груша и князь", "Пятьдесят тысяч за Грушу, князь, который не умеет любить, соперница, ярмарка на Волге и ночь на берегу реки."),
        ep("The Enchanted Wanderer", "XVIII", "XX", "20h_ladoga_silence",
           "Grusha’s story, the war in the Caucasus, the Admiralty Square show-booth and the monastery, where Father Izmail learns what is to become of him.",
           "Очарованный странник", "Рассказ Груши, война на Кавказе, балаган на Адмиралтейской площади и монастырь, где отец Измаил узнаёт, что с ним будет.")],
    "ru": {
        "title": "Очарованный странник",
        "author": "Николай Лесков",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1873 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "На пароходе по Ладожскому озеру к пассажирам присоединяется огромный седой человек в монашеском подряснике и, когда его просят рассказать о своей жизни, начинает рассказ: Иван Северьяныч Флягин, бывший крепостной кучер и удивительный знаток лошадей. Ему много раз суждено было погибнуть, и он ни разу не погиб; он нечаянно убил монаха, нанимался нянькой, бился с татарином на плётках, десять лет жил в плену у кочевников, был у князя конэсером и полюбил цыганку Грушу так, что это стоило обоим всего. В повести есть смерть монаха от кнута, поединок на плётках, в котором погибает человек, и самоубийство.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Лесков #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Лесков", "Николай Лесков", "Очарованный странник", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == {m["name"] for m in meta}, used ^ {m["name"] for m in meta}
assert set(ART.values()) <= used and set(B["fx"]) <= used and {f["art"] for f in FIGS} <= used
assert all(isinstance(v, list) and len(v) == 3 for v in B["focus"].values())
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")

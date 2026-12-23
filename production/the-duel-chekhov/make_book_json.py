#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names and alt texts from make_art.py."""
import json
from make_art import NAMES, ALT

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI"]
EN = ["The Bay at Morning", "The Heat of the Day", "Dinner at the Doctor’s", "The Fall of Laevsky", "Bathing Hour", "The Road to the Yellow River", "Fire on the Hill", "The Drive Home",
      "A Night Confession", "Marya Konstantinovna", "Von Koren and the Doctor", "The Name-Day Party", "The Notes", "A Walk by the Sea", "The Challenge", "The Embankment",
      "Storm in the Night", "The Deacon’s Walk", "The Duel", "After the Shot", "Von Koren Departs"]
RU = ["Утро у залива", "Дневной зной", "Обед у доктора", "Падение Лаевского", "Купальный час", "Дорога к Жёлтой реке", "Костёр на горе", "Возвращение",
      "Ночное признание", "Марья Константиновна", "Фон Корен и доктор", "Именины", "Записки", "Прогулка у моря", "Вызов", "Набережная",
      "Гроза ночью", "Прогулка дьякона", "Дуэль", "После выстрела", "Отъезд фон Корена"]
assert len(K) == len(EN) == len(RU) == 21

rows = json.load(open("The_Duel_Chekhov_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}

D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
rainy = {"74_cloud_over_sea_talk", "75_samoylenko_lightning", "76_wind_dust_embankment", "78_lightning_window_storm", "82_deacon_dark_road_sea", "83_dukhan_wet_flag_cart", "97_rain_wind_waves", "102_boat_in_dark_waves"}
flick = {n for n in ALT if n.split("_")[0].lstrip("0123456789") != "" or True} if False else {"05_letter_husband_dead", "39_letter_candle", "41_samoylenko_nightcap_window", "42_wine_peaches_table", "43_koren_desert_vision",
         "43b_naples_sea_poor_fauna", "43c_despots_flies_picture", "47_nadya_fever_bed", "58_notes_hysterics", "68_pavilion_cold_brandy", "71_muridov_back_door_candle", "77_laevsky_night_poem",
         "79_laevsky_remorse_candle", "81_nadya_mummy_blanket", "33_nadya_on_the_hill_fire", "34_deacon_vision_procession", "36_picnic_fish_soup", "16_dinner_argument", "18_dinner_quarrel", "56_post_game_table"}
FX = {n: "rain" for n in rainy}
FX.update({n: "flicker" for n in flick})

# one picture opens each part (the first scene of that part, or the nearest scene before it)
first_of = {}
for s in scenes:
    first_of.setdefault(byid[s["id"]]["part"], s["art"])
ART = {}
last = scenes[0]["art"]
for k in K:
    last = first_of.get(k, last)
    ART[k] = last


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


FIGS = [fig("11_dinner_rice_soup", "Dinner for two", "Обед вдвоём"), fig("16_dinner_argument", "The argument at the doctor’s table", "Спор за столом у доктора"),
        fig("24_bathing_hut", "The ladies’ bathing hut", "Купальня для дам"), fig("29_cliff_ledge_road", "The cliff road", "Дорога над обрывом"),
        fig("36_picnic_fish_soup", "The picnic", "Пикник"), fig("45_marya_sofa_confession", "A confession on the sofa", "Признание на диване"),
        fig("59_phosphorescent_sea", "The phosphorescent sea", "Фосфоресцирующее море"), fig("74_cloud_over_sea_talk", "The cloud over the sea", "Туча над морем"),
        fig("85_carriage_clearing_waiting", "The clearing at dawn", "Поляна на рассвете"), fig("101_pier_lamps_boatmen", "The pier", "Пристань")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

SRC_EN = ("Russian text from ru.wikisource.org («Дуэль», 1891), compared word for word with the copy at lib.ru; one clear scanning slip (дькон for дьякон) was put right, "
          "variant spellings of numerals and abbreviations were kept as in the Wikisource text. Chekhov’s chapters are numbered I-XXI; their titles were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки («Дуэль», 1891), сверенный слово в слово с копией на lib.ru; исправлена одна явная опечатка распознавания (дькон вместо дьякон), "
          "варианты написания числительных и сокращений оставлены, как в Викитеке. Главы у Чехова пронумерованы I-XXI; названия глав сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

EPS = [("I", "III", "The Bay at Morning", "Утро у залива", "04_northern_pines",
        "In a hot Caucasian seaside town the idle official Laevsky tires of his life and of the woman who followed him. Dr Samoylenko tries to help, and at dinner the zoologist von Koren says plainly what he thinks of such men.",
        "В жарком кавказском приморском городке праздный чиновник Лаевский тяготится жизнью и женщиной, которая поехала за ним. Доктор Самойленко старается помочь, а за обедом зоолог фон Корен прямо говорит, что думает о таких людях."),
       ("IV", "VII", "The Road to the Yellow River", "Дорога к Жёлтой реке", "31_meadow_drying_shed",
        "The quarrel at table goes on, the town bathes and gossips, and a picnic party drives out along the cliff road to the Yellow River, where an evening on the hill shows what each of them is made of.",
        "Ссора за столом продолжается, город купается и сплетничает, а компания пикника едет по дороге над обрывом к Жёлтой реке; вечер на горе показывает, чего стоит каждый."),
       ("VIII", "XII", "A Night Confession", "Ночное признание", "43_koren_desert_vision",
        "After the drive home Laevsky goes to the doctor at night with a confession. Marya Konstantinovna speaks her mind, von Koren will not give way, and the name-day party ends with two small notes.",
        "После возвращения Лаевский ночью идёт к доктору с признанием. Марья Константиновна говорит, что думает, фон Корен не уступает, а именины заканчиваются двумя маленькими записками."),
       ("XIII", "XVI", "The Challenge", "Вызов", "74_cloud_over_sea_talk",
        "A walk by the sea ends in a discovery. Laevsky challenges von Koren, the seconds are found, and on the embankment before the storm von Koren and the deacon argue about reason and mercy.",
        "Прогулка у моря заканчивается открытием. Лаевский вызывает фон Корена, находятся секунданты, а на набережной перед грозой фон Корен и дьякон спорят о разуме и милосердии."),
       ("XVII", "XXI", "The Duel at Dawn", "Дуэль на рассвете", "86_green_rays_sunrise",
        "A storm in the night, the deacon’s walk to the Yellow River, the duel in the grey light and a quiet, changed morning after it. Von Koren sails away, and the sea shows who was right.",
        "Гроза ночью, путь дьякона к Жёлтой реке, дуэль в сером свете и тихое, изменившееся утро после неё. Фон Корен уезжает, и море показывает, кто был прав.")]

B = {
    "slug": "the-duel-chekhov",
    "prefix": "The_Duel_Chekhov",
    "lang": "en",
    "title": "The Duel",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1891,
    "title_original": "Дуэль",
    "publication_note": "first published in 1891 in «Новое время» (September-October); a long story of a Caucasian seaside town",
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
        ["vint", "a Russian card game close to whist, played for small stakes in the evenings; the men of the town are never out of it."],
        ["dukhan", "a roadside tavern of the Caucasus, here kept by the Abkhazian Kerbalay, where the picnic party stops on the Yellow River."],
        ["deacon", "a junior cleric of the Orthodox Church, here the young and cheerful Pobyedov, a guest and a listener at von Koren’s table."],
        ["zoologist", "von Koren is a naturalist preparing a scientific expedition to the Pacific coast; his talk of the survival of the fittest runs through the story."],
        ["second", "a friend who acts for a man in a duel, arranges terms and keeps the rules of the field."],
        ["verst", "an old Russian measure of distance, about a kilometre."],
        ["Black River and Yellow River", "two mountain streams of the Caucasian coast that meet near the tavern; the water of the first is dark, of the second pale."],
        ["superfluous man", "a figure of Russian literature, an educated and idle man who finds no use for his gifts; Laevsky is its late example."],
        ["Spencer", "Herbert Spencer, the English philosopher whose ideas of social evolution von Koren quotes."],
        ["name-day", "the feast of the saint whose name a person bears, kept like a birthday."]],
    "thumb_art": "86_green_rays_sunrise",
    "thumb_position": "50% 60%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#26304f", "#14241a"],
    "summary": "In a Caucasian seaside town an idle official, an honest doctor, a hard zoologist and a young deacon live through one summer that ends at dawn on the Yellow River. Chekhov’s long story of weakness, judgement and the chance of a second life.",
    "site_description": "Laevsky, a government clerk in a hot Caucasian port, has run out of love for the woman he took from her husband and run out of faith in himself. The good Dr Samoylenko tries to patch things up; the zoologist von Koren, a man of iron theories, thinks such people should be done away with. A summer of dinners, bathing, gossip and a picnic on the Yellow River brings the three to a challenge and a duel at dawn, watched by a young deacon from the corn. What happens at the barrier, and in the weeks after it, is one of the most humane endings in Chekhov: people turn out to be neither as bad nor as fixed as their judges said.",
    "tags": ["Chekhov", "Anton Chekhov", "The Duel", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [{"title": t, "from_part": a, "to_part": b, "thumb_art": art, "blurb": bl, "title_ru": tr, "blurb_ru": blr} for a, b, t, tr, art, bl, blr in EPS],
    "ru": {
        "title": "Дуэль",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1891 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Лаевский, мелкий чиновник в жарком кавказском порту, разлюбил женщину, которую увёз от мужа, и потерял веру в себя. Добрый доктор Самойленко пытается всё уладить; зоолог фон Корен, человек железных теорий, считает, что таких людей нужно уничтожать. Лето обедов, купаний, сплетен и пикник на Жёлтой реке приводят троих к вызову и дуэли на рассвете, за которой из кукурузы наблюдает молодой дьякон. Чем кончается всё у барьера и в недели после него, одна из самых человечных развязок у Чехова: люди оказываются не такими дурными и не такими окостенелыми, как говорили их судьи.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Чехов #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Дуэль", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
for e in B["episodes"]: assert e["thumb_art"] in used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")

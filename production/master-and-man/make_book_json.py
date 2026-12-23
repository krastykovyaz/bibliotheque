#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
EN = ["The Money in the Pocketbook", "The Road to Grishkino", "Lost in the Fields", "At Taras’s House", "Into the Ravines", "The Night in the Snow",
      "Nikita Keeps Warm", "The Master Rides Away", "The Return", "Waking"]
RU = ["Деньги в бумажнике", "Дорога в Гришкино", "Сбились с дороги", "У Тараса", "В овраги", "Ночь в снегу",
      "Никита греет себя", "Хозяин уезжает", "Возвращение", "Пробуждение"]
NAMES_ALT = {
 "01_money_chest": "Vasily Andreich counts banknotes at a table under the lamp, an open strongbox at the wall and icons above",
 "02_nikita_axe": "Nikita in his worn grey gown with an axe at the chopping block, coloured splinters round him, the mistress watching",
 "03_yard_well": "The farmyard in the cold morning: Nikita leads the bay horse Mukhorty by the well, the master and his wife by the house",
 "04_harnessing": "Before the barn Nikita and a farmhand harness Mukhorty to the sleigh",
 "05_porch_departure": "On the porch the master’s wife and Vasily Andreich in his fur coat, the boy and the loaded sleigh waiting in the wind",
 "06_cook_cottage": "In the hired men’s cottage Nikita talks with the cook beside the white stove",
 "07_leaving_kresty": "The sleigh leaves Kresty past snowy huts, the wife a small figure behind, the wind rising",
 "08_sleigh_talk": "Vasily Andreich and Nikita ride on in the sleigh past stakes marking the road across a white plain",
 "09_lost_stakes": "The road has vanished in the blizzard; Nikita stands by Mukhorty while the master waits in the sleigh",
 "10_potato_field": "Nikita on a half-buried potato field where the horse has wandered off the road",
 "11_willows_washing": "A hut with frozen laundry on a line, willows and a barn: the travellers have come back to a village by mistake",
 "12_grishkino_isay": "At Grishkino the peasant Isay stands by the sleigh among snowy huts, a lit window behind",
 "13_overtaking_peasants": "Three peasants in another sleigh overtake the master’s sleigh in the whirling snow",
 "14_trust_the_horse": "Dusk and a thickening storm: the travellers let the horse choose the way between the stakes",
 "15_taras_door": "At night before Taras’s brick house Nikita, the old master Taras and Petrukha speak while the sleigh waits",
 "16_shed_animals": "In the warm shed Nikita tends Mukhorty among hens, sheep and a dog, Petrukha beside him",
 "17_taras_cottage": "In Taras’s big cottage the family and the guests sit at a table with samovar and bread, children watching from the stove",
 "18_no_vodka": "Taras and Vasily at the table, the old woman offering a bottle while Nikita stands refusing the vodka",
 "19_samovar_talk": "Vasily Andreich talks over tea at the table, the samovar glowing, Nikita on the bench",
 "20_division_quarrel": "The old man Taras argues with his sons about dividing the household, Vasily Andreich watching",
 "21_yard_lantern": "Night in the yard: old Taras with a lantern, Petrukha with a horse, Nikita and the master ready to leave",
 "22_petrukha_leads": "Petrukha rides ahead in a little sleigh to lead the way through the storm at night",
 "23_driving_stakes": "Night and blizzard: the sleigh drives on, the master and Nikita bent against the snow",
 "24_nikita_falls": "Nikita calls from the edge of a ravine, the sleigh on the plain above",
 "25_horse_in_drift": "Mukhorty stuck in a deep drift, Nikita digging him out, Vasily Andreich standing aside",
 "26_unharnessing": "At the second ravine Nikita unharnesses the exhausted horse while Vasily Andreich sways with fatigue",
 "27_matches_flag": "Vasily Andreich lights matches in the sleigh, a red flag raised on a pole",
 "28_nikita_hole": "Nikita burrows into a hole in the snow beside the sleigh, the horse standing blanketed",
 "29_counting_grove": "Vasily Andreich in the sleigh dreams of a grove, an abacus and money",
 "30_millionaire_thoughts": "The master’s thoughts of his estate, his houses and his bags of gold",
 "31_moon_nikita_snowed": "A moonlit sky: the master in the sleigh, Nikita buried in snow beside it",
 "32_watch_midnight": "The master’s watch in the light of a match, two o’clock by the clock",
 "33_wolf_howls": "A black wolf on the snow in the moonlight, the sleigh and the horse near",
 "34_mounting": "Vasily Andreich climbs onto Mukhorty’s back to ride away from the sleigh, Nikita staying behind",
 "35_nikita_calm": "Nikita in the sleigh in the night, calm, a bright glow in the sky",
 "36_nikita_lies_down": "The sleigh heaped with snow, Nikita lying in it",
 "37_mugwort": "Vasily Andreich on horseback among mugwort bushes in the whirling snow",
 "38_neigh_in_snow": "The horse neighs as the master clings to its neck in the storm",
 "39_prayer_nicholas": "Vasily Andreich prays to St Nicholas, the icon glowing in the snowy air",
 "40_vasily_returns": "Vasily Andreich returns to the sleigh and finds Nikita under the snow",
 "41_lying_on_nikita": "Vasily Andreich lies down on Nikita to warm him in the sleigh, the horse standing near",
 "42_dream_candle_box": "In his dream Vasily Andreich stands in the shop with a box of candles while his wife is calling",
 "43_free_snow": "A pale dawn light in the snowy sleigh",
 "44_cart_dream": "Nikita’s dream: a cart carried across a river in a golden evening light",
 "45_dug_out": "Peasants dig the sleigh out of the snow in the morning",
 "46_nikita_deathbed": "Nikita lies on the bench in the cottage with a candle, his family round him",
}
ALT = NAMES_ALT
D = [[0.5, 0.65], [0.3, 0.7], [0.72, 0.65]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
 "01_money_chest": [[0.45, 0.65], [0.25, 0.5], [0.7, 0.35]], "02_nikita_axe": [[0.7, 0.7], [0.38, 0.5], [0.88, 0.7]], "03_yard_well": [[0.4, 0.8], [0.75, 0.75], [0.5, 0.5]],
 "05_porch_departure": [[0.25, 0.7], [0.7, 0.8], [0.4, 0.5]], "06_cook_cottage": [[0.4, 0.8], [0.6, 0.8], [0.15, 0.5]], "17_taras_cottage": [[0.5, 0.65], [0.15, 0.4], [0.9, 0.9]],
 "32_watch_midnight": [[0.56, 0.5], [0.2, 0.65], [0.8, 0.6]], "33_wolf_howls": [[0.72, 0.55], [0.3, 0.8], [0.4, 0.5]], "46_nikita_deathbed": [[0.5, 0.7], [0.2, 0.8], [0.85, 0.8]],
 "42_dream_candle_box": [[0.4, 0.8], [0.5, 0.2], [0.9, 0.8]],
})
SNOWY = ["07_leaving_kresty", "08_sleigh_talk", "09_lost_stakes", "10_potato_field", "11_willows_washing", "12_grishkino_isay", "13_overtaking_peasants", "14_trust_the_horse", "15_taras_door",
         "21_yard_lantern", "22_petrukha_leads", "23_driving_stakes", "24_nikita_falls", "25_horse_in_drift", "26_unharnessing", "27_matches_flag", "28_nikita_hole", "29_counting_grove",
         "30_millionaire_thoughts", "31_moon_nikita_snowed", "33_wolf_howls", "34_mounting", "35_nikita_calm", "36_nikita_lies_down", "37_mugwort", "38_neigh_in_snow", "39_prayer_nicholas",
         "40_vasily_returns", "41_lying_on_nikita", "43_free_snow", "45_dug_out", "05_porch_departure", "03_yard_well", "02_nikita_axe", "04_harnessing"]
FX = {n: "snow" for n in SNOWY}
FX.update({"01_money_chest": "flicker", "06_cook_cottage": "flicker", "17_taras_cottage": "flicker", "18_no_vodka": "flicker", "19_samovar_talk": "flicker", "20_division_quarrel": "flicker",
           "32_watch_midnight": "flicker", "42_dream_candle_box": "flicker", "46_nikita_deathbed": "flicker", "16_shed_animals": "flicker"})

SRC_EN = ("Russian text from ru.wikisource.org (Tolstoy, Collected Works in 22 volumes, Moscow, 1978-85), compared word for word with az.lib.ru, which keeps an older edition and spelling. "
          "Seven obvious misprints of the web copy were corrected from the other copy (побежал, французский, фордыбачить, с особенной, подбрюшник, бескостречного, настращался) and three "
          "paragraphs split in mid-sentence by the page were rejoined. The story has ten numbered chapters, as in every edition. The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (Л. Н. Толстой, Собрание сочинений в 22 томах, М., 1978-85), сверенный слово в слово с az.lib.ru, где дан более старый извод с прежней орфографией. "
          "Семь явных опечаток веб-копии исправлены по второй копии (побежал, французский, фордыбачить, с особенной, подбрюшник, бескостречного, настращался), три абзаца, разорванных "
          "страницей посреди фразы, склеены. В рассказе десять пронумерованных глав, как во всех изданиях. Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("Master_and_Man_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_money_chest", "II": "08_sleigh_talk", "III": "12_grishkino_isay", "IV": "17_taras_cottage", "V": "24_nikita_falls", "VI": "33_wolf_howls",
       "VII": "35_nikita_calm", "VIII": "39_prayer_nicholas", "IX": "41_lying_on_nikita", "X": "46_nikita_deathbed"}
FIGS = [fig("04_harnessing", "Harnessing Mukhorty", "Запрягают Мухортого"), fig("07_leaving_kresty", "Leaving Kresty", "Выезд из Крестов"), fig("11_willows_washing", "The frozen washing", "Замёрзшее бельё"),
        fig("15_taras_door", "At Taras’s gate", "У ворот Тараса"), fig("20_division_quarrel", "The family dispute", "Семейный спор"), fig("25_horse_in_drift", "Mukhorty in the drift", "Мухортый в сугробе"),
        fig("27_matches_flag", "The red flag", "Красный флажок"), fig("30_millionaire_thoughts", "Dreams of wealth", "Мечты о богатстве"), fig("32_watch_midnight", "The watch", "Часы"),
        fig("38_neigh_in_snow", "The horse neighs", "Лошадь заржала"), fig("42_dream_candle_box", "The dream", "Сон"), fig("45_dug_out", "Dug out of the snow", "Раскопали из-под снега")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "master-and-man",
    "prefix": "Master_and_Man",
    "lang": "en",
    "title": "Master and Man",
    "author": "Leo Tolstoy",
    "author_ru": "Лев Толстой",
    "year": 1895,
    "title_original": "Хозяин и работник",
    "publication_note": "written in 1894-95 and first published in 1895 in «Северный вестник» and the book form the same year",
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
        ["Mukhorty", "the horse’s name, from the Russian colour word ‘mukhortyi’: a bay with pale, mealy patches on the muzzle and underside."],
        ["fathom", "here the Russian sazhen, a little over two metres (seven feet)."],
        ["verst", "an old Russian measure of distance, a little over a kilometre."],
        ["desyatina", "a land measure of about 2.7 acres (1.1 hectares)."],
        ["St Nicholas’s day", "6 December (old style), the winter feast of St Nicholas, a great church holiday; the story begins on the day after it."],
        ["churchwarden", "the elected warden of the parish church, a respected local office, which Vasily Andreich holds and is proud of."],
        ["sarafan", "the long sleeveless dress of a Russian peasant woman."],
        ["samovar", "the metal urn in which water for tea was boiled."]],
    "thumb_art": "33_wolf_howls",
    "thumb_position": "50% 65%",
    "thumb_sub": "A STORY<br>AUDIOBOOK",
    "cover_bg": ["#0e1630", "#070b18"],
    "summary": "A rich merchant, Vasily Andreich, sets out in a snowstorm to buy a grove cheaply, taking his hired man Nikita with him. Lost in the fields, the two face the night. A short, great story of how a man learns what he has lived for.",
    "site_description": "On the day after St Nicholas’s day the merchant Vasily Andreich Brekhunov cannot wait to buy a grove from a neighbouring landowner before anyone else does. He sets out at once in a sleigh with his hired man Nikita and the bay horse Mukhorty, in spite of the weather. A snowstorm closes in. They lose the road, reach a village by mistake, set out again, and are caught on the open plain at night. Tolstoy wrote this story soon after finishing the great novels and it is one of the strongest things he ever wrote on what a life is for.",
    "tags": ["Tolstoy", "Leo Tolstoy", "Master and Man", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Tolstoy #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "The Road", "from_part": "I", "to_part": "III", "thumb_art": "08_sleigh_talk",
         "blurb": "In a hurry to buy a grove, Vasily Andreich sets out through the cold with his hired man Nikita. The road disappears, the village turns up where it should not, and the day darkens.",
         "title_ru": "Дорога",
         "blurb_ru": "Торопясь купить рощу, Василий Андреич едет в мороз с работником Никитой. Дорога пропадает, деревня оказывается не там, где надо, и день темнеет."},
        {"title": "The Storm", "from_part": "IV", "to_part": "VI", "thumb_art": "24_nikita_falls",
         "blurb": "At Taras’s house they warm themselves while the family quarrels over dividing the household, then Petrukha sees them to the turning and they set out into the night again. The ravines, the blizzard and the long hours in the snow begin.",
         "title_ru": "Буря",
         "blurb_ru": "У Тараса они греются, пока в доме спорят о разделе, потом Петруха провожает их до поворота, и они снова едут в ночь. Овраги, метель и долгие часы в снегу."},
        {"title": "The Night", "from_part": "VII", "to_part": "X", "thumb_art": "41_lying_on_nikita",
         "blurb": "The master rides away alone, and rides back. What he does at the end of the night is what Tolstoy wrote the whole story for.",
         "title_ru": "Ночь",
         "blurb_ru": "Хозяин уезжает один и возвращается. То, что он делает в конце ночи, и есть то, ради чего Толстой написал весь рассказ."}],
    "ru": {
        "title": "Хозяин и работник",
        "author": "Лев Толстой",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1895 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "На другой день после Николина дня купец Василий Андреич Брехунов спешит купить рощу у соседа, пока её не перехватили. Он выезжает немедленно на санях с работником Никитой и мухортой лошадью, несмотря на погоду. Поднимается метель. Они сбиваются с дороги, по ошибке выезжают в деревню, едут дальше и ночью застревают в открытом поле. Один из самых сильных рассказов Толстого о том, для чего человек живёт.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА",
        "hashtags": "#Толстой #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Толстой", "Лев Толстой", "Хозяин и работник", "аудиокнига", "аудиокнига на русском", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")

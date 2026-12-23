#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json / scenes_plan.json (build_inputs.py); picture names from make_art.py; descriptions of the pictures (alt texts) from the scene lists."""
import json, re
from make_art import NAMES

K = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV","XVI","XVII","XVIII","XIX","XX","XXI","XXII","XXIII","XXIV","XXV","XXVI","XXVII","XXVIII","XXIX","XXX",
     "XXXI","XXXII","XXXIII","XXXIV","XXXV","XXXVI","XXXVII","XXXVIII","XXXIX","XL","XLI","XLII","XLIII","XLIV","XLV","XLVI"]
EN = ["A Spring Evening at the Window", "Gedeonovsky Brings News", "The Horseman", "Panshin", "Old Lemm", "The Sonata", "Lavretsky Returns", "The Lavretskys", "The Old Man’s Anger",
      "The Anglomaniac", "Fedya", "The Student in Moscow", "The General’s Daughter", "The Spartan’s Visit", "Marriage and Paris", "The Note", "The Morning After", "The Road to Lavriki",
      "Glafira’s House", "The First Morning at Lavriki", "Lavriki Set in Order", "Lemm Talks of Music", "Under the Old Lime-Tree", "Liza and Her Mother", "Mikhalevich", "A Day at Vasilyevskoye",
      "The Carriage in the Dark", "Lemm Leaves", "Marya Dmitrievna Relents", "Lavretsky Alone", "Doubt", "Hard Days", "A Hot Evening", "The Night Garden", "Liza’s Upbringing", "The Wife Returns",
      "Wandering Through the Town", "A Trying Day", "Varvara Pavlovna Calls", "Preference and Music", "A Day and a Half at Vasilyevskoye", "The Last Meeting", "Marya Dmitrievna’s Study", "Sunday",
      "Marfa Timofeevna Pleads", "Epilogue"]
RU = ["Весенний вечер у окна", "Новости Гедеоновского", "Всадник", "Паншин", "Старик Лемм", "Соната", "Возвращение Лаврецкого", "Род Лаврецких", "Гнев старика", "Англоман", "Федя",
      "Студент в Москве", "Дочь генерала", "Визит спартанца", "Женитьба и Париж", "Записка", "Наутро", "Дорога в Лаврики", "Дом Глафиры", "Первое утро в Лавриках", "Лаврики приводятся в порядок",
      "Лемм говорит о музыке", "Под старой липой", "Лиза и её мать", "Михалевич", "День в Васильевском", "Карета в темноте", "Лемм уезжает", "Марья Дмитриевна смягчается", "Лаврецкий один",
      "Сомнение", "Тяжёлые дни", "Жаркий вечер", "Ночной сад", "Воспитание Лизы", "Возвращение жены", "Блуждание по городу", "Трудный день", "Визит Варвары Павловны", "Преферанс и музыка",
      "Полтора дня в Васильевском", "Последнее свидание", "Кабинет Марьи Дмитриевны", "Воскресенье", "Мольба Марфы Тимофеевны", "Эпилог"]
assert len(K) == len(EN) == len(RU) == 46

plan = json.load(open("scenes_plan.json", encoding="utf-8"))
ALT = {}
for s in plan:
    ALT.setdefault(s["art"], s["description"].rstrip("."))
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FX = {}
for n, d in ALT.items():
    dl = d.lower()
    if re.search(r"\brain\b|raining|rainy|downpour", dl): FX[n] = "rain"
    elif re.search(r"\bsnow", dl): FX[n] = "snow"
    elif re.search(r"candle|lamp|lamplight|firelight|candlelit|lit by|by lamp|lantern", dl): FX[n] = "flicker"

SRC_EN = ("Russian text from ru.wikisource.org («Дворянское гнездо», chapters I-XLV and the Epilogue), compared word for word with az.lib.ru; only two scan errors of the Wikisource copy "
          "were restored (each restores a word; none removes one), and the Epilogue is numbered XLVI here, in the order of the chapters. The English translation was made for this edition, "
          "paragraph for paragraph; French, German and Italian phrases are left as written and explained in the notes.")
SRC_RU = ("Текст из русской Викитеки («Дворянское гнездо», главы I-XLV и «Эпилог»), сверенный слово в слово с az.lib.ru; исправлены только две ошибки распознавания викитечного текста "
          "(каждая правка восстанавливает слово, ни одно слово не удалено), а Эпилог пронумерован здесь XLVI, по порядку глав. "
          "Английский перевод сделан для этого издания, абзац за абзацем; французские, немецкие и итальянские фразы оставлены как в оригинале и объяснены в примечаниях.")

rows = json.load(open("A_Nest_of_Gentlefolk_voice_script.json", encoding="utf-8"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json", encoding="utf-8"))
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))
ART = {}
for s in scenes:
    ART.setdefault(byid[s["id"]]["part"], s["art"])
assert list(ART) == K, set(K) ^ set(ART)


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


exec(open("figures_def.py", encoding="utf-8").read()) if __import__("os").path.exists("figures_def.py") else None
FIGS = globals().get("FIGS_LIST", [])
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

gl = []
SKIP = set()
for l in open("glossary_all.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        if a.lower() not in SKIP and a:
            gl.append([a, b])

exec(open("episodes_def.py", encoding="utf-8").read())      # defines EP

B = {
    "slug": "a-nest-of-gentlefolk", "prefix": "A_Nest_of_Gentlefolk", "lang": "en", "title": "A Nest of Gentlefolk", "author": "Ivan Turgenev", "author_ru": "Иван Тургенев", "year": 1859,
    "title_original": "Дворянское гнездо", "publication_note": "first published in 1859 in the magazine «Современник»",
    "source_note": SRC_EN, "translated_from": "the Russian original", "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": FIGS, "scenes": scenes, "art_alt": ALT, "focus": FOCUS, "fx": FX,
    "glossary": gl, "thumb_art": THUMB, "thumb_position": "50% 40%", "thumb_sub": "A NOVEL<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#1c2236", "#4a3a4a"],
    "summary": "A quiet, heavy-hearted landowner comes home to the provincial town, meets a girl of nineteen who is truer and graver than anyone around her, and is given, for a few weeks, the hope of a second life. Turgenev’s most loved novel: a love story, a farewell to the old gentry, and a book about duty.",
    "site_description": "Spring 1842, a provincial town. Marya Dmitrievna Kalitina and her old aunt Marfa Timofeevna wait for the gossip Gedeonovsky and the news he brings: Fyodor Ivanych Lavretsky, who left his wife in Paris after finding her lover’s note, has come home. The Kalitins’ house is full of music (the old German Lemm, the polished young official Panshin), and in it lives the nineteen-year-old Liza, devout, silent, honest to the bone. Lavretsky, thirty-five and weighed down by his past, settles at his family’s estate Lavriki and slowly learns to hope. Then a Paris newspaper announces that his wife is dead. Turgenev’s fourth novel (1859) is a love story, a portrait of a Russian family over three generations, and a farewell to the world of the old country gentry.",
    "tags": ["Turgenev", "Ivan Turgenev", "A Nest of Gentlefolk", "A House of Gentlefolk", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "public domain", "English audiobook"],
    "hashtags": "#Turgenev #ANestOfGentlefolk #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [{"title": t, "from_part": a, "to_part": b, "thumb_art": art, "blurb": bl, "title_ru": tr, "blurb_ru": blr} for a, b, art, t, tr, bl, blr in EP],
    "ru": {
        "title": "Дворянское гнездо", "author": "Иван Тургенев", "names": dict(zip(K, RU)),
        "note": "Роман 1859 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Весна 1842 года, губернский город О. Марья Дмитриевна Калитина и её старая тётка Марфа Тимофеевна ждут сплетника Гедеоновского: он приносит новость, что Фёдор Иваныч Лаврецкий, оставивший жену в Париже после того, как нашёл записку её любовника, вернулся домой. В доме Калитиных звучит музыка (старый немец Лемм, ловкий молодой чиновник Паншин) и живёт девятнадцатилетняя Лиза, набожная, молчаливая, правдивая до последней черты. Тридцатипятилетний Лаврецкий, придавленный прошлым, поселяется в родовом имении Лаврики и понемногу учится надеяться. Но парижская газета сообщает о смерти его жены. Четвёртый роман Тургенева (1859) — история любви, портрет русской семьи в трёх поколениях и прощание с миром старого дворянства.",
        "thumb_sub": "РОМАН<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Тургенев #Дворянскоегнездо #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Тургенев", "Иван Тургенев", "Дворянское гнездо", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "роман", "слушать книгу"]},
}
used = {s["art"] for s in scenes}
assert used == set(ALT) == set(FOCUS) <= set(NAMES), (used ^ set(ALT), used - set(NAMES))
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used and THUMB in used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures,", len(gl), "glossary entries,", len(EP), "episodes")

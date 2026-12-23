#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names, alt texts and effects from the art_N.py files (make_art.py)."""
import json, re
from make_art import NAMES, ALT, FX, FOCUS

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII"]
EN = ["Velchaninov", "The Gentleman with Crape on His Hat", "Pavel Pavlovich Trusotsky", "Wife, Husband and Lover", "Lisa", "An Idle Man’s New Fancy", "Husband and Lover Kiss",
      "Lisa Is Ill", "The Apparition", "At the Cemetery", "Pavel Pavlovich Is to Marry", "At the Zakhlebinins’", "On Whose Edge There Is More", "Sashenka and Nadenka", "Quits",
      "Analysis", "The Eternal Husband"]
RU = [x["title"] for x in json.load(open("source_clean.json", encoding="utf-8"))]
SRC_EN = ("Russian text from ru.wikisource.org (imported there from az.lib.ru), compared word for word with az.lib.ru/d/dostoewskij_f_m/text_0310.shtml: the two copies agree. "
          "About twenty scan errors present in both copies were restored from the context (each restores a word; none removes a word); a page number that stood alone as a paragraph "
          "was dropped and the editorial footnotes of Wikisource were left out. The chapters and their titles are as published (seventeen). "
          "The English translation was made for this edition, paragraph for paragraph; French phrases are left as written and explained in the notes.")
SRC_RU = ("Текст из русской Викитеки (перенесён туда с az.lib.ru), сверенный слово в слово с az.lib.ru/d/dostoewskij_f_m/text_0310.shtml: оба списка совпадают. "
          "Около двадцати ошибок распознавания, общих для обоих списков, исправлены по смыслу (каждая правка восстанавливает слово, ни одно слово не удалено); номер страницы, "
          "оказавшийся отдельным абзацем, убран, редакторские сноски Викитеки опущены. Главы и их названия — как в издании (семнадцать глав). "
          "Английский перевод сделан для этого издания, абзац за абзацем; французские фразы оставлены как в оригинале и объяснены в примечаниях.")

rows = json.load(open("The_Eternal_Husband_voice_script.json", encoding="utf-8"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first = {}
for s in scenes:
    first.setdefault(byid[s["id"]]["part"], s["art"])
ART = {k: first[k] for k in K}                       # the picture at the head of each chapter in the PDF = the picture of its first scene
T = json.load(open("translation_en.json", encoding="utf-8"))
# figures: about one picture every 1,500 English words inside a chapter
FIGS, used = [], set(ART.values())
for k in K:
    paras = T[k]
    cum, nxt = 0, 1400
    starts = {byid[s["id"]]["paragraph"]: s["art"] for s in scenes if byid[s["id"]]["part"] == k}
    for n, p in enumerate(paras, 1):
        cum += len(p.split())
        if n + 1 in starts and cum >= nxt and starts[n + 1] not in used and n + 1 > 1:
            FIGS.append({"part": k, "after": n, "art": starts[n + 1], "caption": None, "caption_ru": None})
            used.add(starts[n + 1]); nxt = cum + 1400
CAPS = {"01_04_old_clerk_memory": ("The old clerk", "Старый чиновник"), "02_05_shout_in_street": ("“Hey, you! Crape on your hat!”", "«Эй, вы! Креп на шляпе!»"),
        "02_09_window_watching": ("At the window", "У окна"), "03_05_grief_speech": ("Pavel Pavlovich’s grief", "Горе Павла Павловича"), "03_10_locked_door": ("The hooked door", "Запертая дверь"),
        "04_05_reading_evening": ("An evening in T——", "Вечер в Т."), "05_05_lisa_comes_out": ("Lisa", "Лиза"), "05_08_lisa_begs": ("Lisa begs", "Лиза просит"),
        "06_05_klavdia_worried": ("Klavdia Petrovna", "Клавдия Петровна"), "07_05_toast_the_dead": ("The toast he refuses", "Тост, от которого он отказывается"), "07_09_the_kiss": ("The kiss", "Поцелуй"),
        "08_05_lisa_sickbed": ("Lisa’s sickbed", "У постели Лизы"), "09_05_boot": ("The boot", "Сапог"), "10_07_sofa_days": ("The sofa days", "Дни на диване"),
        "11_04_begging": ("The request", "Просьба"), "12_05_the_piano": ("At the piano", "У фортепьяно"), "12_09_sleeve": ("A word by the sleeve", "Слово за рукав"),
        "12_15_in_the_arbor": ("In the arbour", "В беседке"), "12_20_departure": ("Leaving the dacha", "Отъезд с дачи"), "13_05_i_loved_you": ("“I loved you”", "«Я вас любил»"),
        "14_04_a_noble_trick": ("Lobov’s plan", "План Лобова"), "15_05_white_night": ("The white night", "Белая ночь"), "15_08_the_landing": ("The landing", "Лестничная площадка"),
        "16_05_zakhlebinin_house_memory": ("The way to the house", "Дорога к дому"), "17_04_buffet_invitation": ("The invitation", "Приглашение")}
for f in FIGS:   # after the second-reader edits the word count moved one XII figure; keep the published placement
    if (f["part"], f["after"], f["art"]) == ("XII", 112, "12_19_pavel_bursts_out"):
        f["after"], f["art"] = 119, "12_20_departure"
    f["caption"], f["caption_ru"] = CAPS[f["art"]]
GL = []
for l in open("glossary_all.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        if a:
            GL.append([a, b])

EP = [("I", "II", "02_01_restaurant_hat", "The Man with the Crape", "Человек с крепом",
       "A Petersburg summer, a lawsuit that goes badly, and a stranger with a black crape band on his hat who keeps crossing Velchaninov’s path, until one night Velchaninov catches him at the door of his flat.",
       "Петербургское лето, плохо идущая тяжба и незнакомец с чёрным крепом на шляпе, который всё попадается Вельчанинову на пути, пока однажды ночью Вельчанинов не застаёт его у двери своей квартиры."),
      ("III", "V", "03_01_threshold_meeting", "Pavel Pavlovich and the Child", "Павел Павлович и девочка",
       "The visitor is Pavel Pavlovich, the husband of a woman Velchaninov once loved and who is now dead. His talk is all servility and malice; and in a squalid lodging Velchaninov finds Lisa, the girl he cannot leave there.",
       "Гость — Павел Павлович, муж женщины, которую Вельчанинов когда-то любил и которой уже нет в живых. Речи его — сплошное подобострастие и яд; а в убогом углу Вельчанинов находит Лизу, которую не может там оставить."),
      ("VI", "VIII", "06_03_arrival_at_dacha", "The Dacha and the Kiss", "Дача и поцелуй",
       "Lisa is taken to Klavdia Petrovna’s dacha, and Velchaninov tells her he believes the child is his own daughter. Pavel Pavlovich, half drunk, shows him the horns, tells how he found Bagautov’s letters to his wife, and in a strange scene demands a kiss; then Lisa falls ill, and Pavel Pavlovich turns up in Bagautov’s funeral procession.",
       "Лизу отвозят на дачу к Клавдии Петровне, и Вельчанинов признаётся ей, что считает девочку своей дочерью. Павел Павлович, полупьяный, показывает ему рога, рассказывает, как нашёл письма Багаутова к своей жене, и в странной сцене требует поцелуя; затем Лиза заболевает, а Павел Павлович оказывается в похоронной процессии Багаутова."),
      ("IX", "XI", "09_07_white_figure", "The Apparition", "Привидение",
       "A night in which Velchaninov wakes to a white figure in his room; Lisa’s death and the cemetery; and Pavel Pavlovich, drunk and then spruce, announces that he is going to marry.",
       "Ночь, когда Вельчанинов просыпается от белой фигуры в комнате; смерть Лизы и кладбище; и Павел Павлович, сперва пьяный, затем щеголеватый, объявляет, что женится."),
      ("XII", "XIII", "12_01_dacha_arrival", "At the Zakhlebinins’", "У Захлебининых",
       "Pavel Pavlovich brings Velchaninov to his bride’s family, a household of daughters, proverbs and games; the fiery Nadya; and then a night when old accounts are opened.",
       "Павел Павлович везёт Вельчанинова в дом невесты, где много дочерей, пословиц и игр; огненная Надя; а затем ночь, когда вскрываются старые счёты."),
      ("XIV", "XV", "15_06_struggle", "Lobov and the Razor", "Лобов и бритва",
       "A young man, Lobov, bursts in to announce that he and Nadya have given each other their word and to demand that Pavel Pavlovich step aside; then the night of storm, wine, a seizure of pain, a dream, and the razor.",
       "Врывается молодой человек Лобов и объявляет, что они с Надей дали друг другу слово, и требует, чтобы Павел Павлович отступился; затем ночь грозы, вина, приступа боли, сна и бритвы."),
      ("XVI", "XVII", "17_03_pavel_appears", "Analysis and the Eternal Husband", "Анализ и вечный муж",
       "The morning after: Velchaninov searches himself, and Pavel Pavlovich’s motives. Two years on, at a railway station, the two men meet again.",
       "Наутро после: Вельчанинов разбирает себя и побуждения Павла Павловича. Два года спустя, на железнодорожной станции, двое мужчин встречаются вновь.")]

B = {
    "slug": "the-eternal-husband", "prefix": "The_Eternal_Husband", "lang": "en", "title": "The Eternal Husband", "author": "Fyodor Dostoevsky", "author_ru": "Фёдор Достоевский", "year": 1870,
    "title_original": "Вечный муж", "publication_note": "first published in 1870 in the magazine «Заря»",
    "source_note": SRC_EN, "translated_from": "the Russian original", "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": FIGS, "scenes": scenes,
    "art_alt": {n: ALT[n] for n in NAMES}, "focus": {n: FOCUS.get(n, [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]) for n in NAMES}, "fx": {n: v for n, v in FX.items() if n in NAMES},
    "glossary": GL, "thumb_art": "03_02_hat_with_crape", "thumb_position": "50% 45%", "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#14181c", "#2a3a40"],
    "summary": "A Petersburg gentleman is stalked by a stranger with a crape-banded hat: the husband of his dead former lover, who has a daughter with him. Dostoevsky’s dark comedy of jealousy, guilt and friendship.",
    "site_description": "A hot Petersburg summer. Alexei Ivanovich Velchaninov, idle, nervous and tied to a lawsuit, keeps meeting a stranger with a black crape band on his hat; one night the stranger is at his door. He is Pavel Pavlovich Trusotsky, the husband of Natalya Vasilyevna, a woman Velchaninov loved nine years ago in the provincial town of T—— and who has just died. The visitor is humble, grinning, tearful and menacing by turns, and he has a little daughter, Lisa, whom Velchaninov cannot leave to his care. What follows is a duel of confession and malice, of kisses and razors, between the lover and the ‘eternal husband’. Dostoevsky’s novella of 1870, in seventeen chapters, in a full-cast audiobook with a reading edition.",
    "tags": ["Dostoevsky", "Fyodor Dostoevsky", "The Eternal Husband", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "public domain", "English audiobook"],
    "hashtags": "#Dostoevsky #TheEternalHusband #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [{"title": t, "from_part": a, "to_part": b, "thumb_art": art, "blurb": bl, "title_ru": tr, "blurb_ru": blr} for a, b, art, t, tr, bl, blr in EP],
    "ru": {
        "title": "Вечный муж", "author": "Фёдор Достоевский", "names": dict(zip(K, RU)),
        "note": "Повесть 1870 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Жаркое петербургское лето. Алексей Иванович Вельчанинов, праздный, нервный, связанный тяжбой, то и дело встречает незнакомца с чёрным крепом на шляпе; однажды ночью тот стоит у его двери. Это Павел Павлович Трусоцкий, муж Натальи Васильевны, которую Вельчанинов любил девять лет назад в губернском городе Т. и которая только что умерла. Гость то смиренен, то ухмыляется, то плачет, то грозит, и у него есть маленькая дочь Лиза, которую Вельчанинов не может оставить на его попечении. Дальше — поединок исповеди и злобы, поцелуев и бритвы между любовником и «вечным мужем». Повесть Достоевского 1870 года, в семнадцати главах, в аудиокниге по ролям и в издании для чтения.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Достоевский #Вечныймуж #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Достоевский", "Фёдор Достоевский", "Вечный муж", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"]},
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(B["art_alt"]), (used ^ set(NAMES))
assert set(B["art"].values()) <= used and set(B["fx"]) <= used and {f["art"] for f in B["figures"]} <= used
for e in B["episodes"]:
    assert e["thumb_art"] in used, e["thumb_art"]
assert B["thumb_art"] in used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures,", len(GL), "glossary entries")

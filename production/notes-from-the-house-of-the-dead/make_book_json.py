#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py); picture names, chapter pictures and print figures from make_art.py (art_1..art_17.py); chapter titles from titles.txt.
Keys: "I.0" = the Introduction, "I.1" ... "I.11" = Part One, "II.1" ... "II.10" = Part Two."""
import json, re
from make_art import NAMES, PART_ART, FIGURES

src = json.load(open("source_clean.json", encoding="utf-8"))
K = [x["part"] for x in src]
EN, RU = {}, {}
for l in open("titles.txt", encoding="utf-8").read().split("\n"):
    p = [x.strip() for x in l.split("|")]
    if len(p) == 3 and p[0] in K:
        EN[p[0]], RU[p[0]] = p[1], p[2]
assert set(EN) == set(K), set(K) - set(EN)

SRC_EN = ("Russian text from ru.wikisource.org (the ten-volume Collected Works, Moscow 1957, which follows the last lifetime edition of 1875), compared word for word with the az.lib.ru copy of the same edition; the two copies "
          "agree, and only plain scanning and printing faults are corrected, four in all, each restoring a word or a sign and none removing a real word. The author's footnotes on words of prison slang are given in the glossary, "
          "except the note on punishments, which stands at the head of Part Two, chapter III. Chapters are marked by their numbers within the Part (Part One: Introduction and I-XI; Part Two: I-X). "
          "The English translation was made for this edition, paragraph for paragraph; French, Latin and Polish phrases are kept as written and explained in the notes.")
SRC_RU = ("Текст по русской Викитеке (Собрание сочинений в десяти томах, Москва, 1957, по последнему прижизненному изданию 1875 года), сверенный слово в слово с копией того же издания на az.lib.ru; "
          "копии совпадают, исправлены только явные ошибки распознавания и набора, всего четыре, и каждая восстанавливает слово или знак, ни одно настоящее слово не удалено. Авторские сноски к острожным словам даны в словаре, "
          "кроме примечания о наказаниях, которое стоит в начале главы III части второй. Главы отмечены номерами внутри части (часть первая: введение и I-XI; часть вторая: I-X). "
          "Английский перевод сделан для этого издания, абзац за абзацем; французские, латинские и польские фразы оставлены как написаны и объяснены в примечаниях.")


def human(n): return re.sub(r"^\d+_", "", n).replace("_", " ")
ALT = {n: "Illustration: " + human(n) for n in NAMES}
scenes = json.load(open("scenes.json"))
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in NAMES}
FX = {}
for n in NAMES:
    h = human(n)
    if re.search(r"candle|lamp|night|evening|fire|tallow|stove|firebox", h): FX[n] = "flicker"
    if re.search(r"\brain|storm|downpour", h): FX[n] = "rain"
    if re.search(r"snow|frost|sleigh|sledge", h): FX[n] = "snow"

gl = []
seen = set()
for l in open("glossary_all.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        if a and a.lower() not in seen:
            seen.add(a.lower()); gl.append([a, b])

# episodes: (from chapter, to chapter, from paragraph or None, to paragraph or None, thumbnail chapter or None). Whole chapters where the minutes allow; five cuts fall inside a chapter, at paragraph
# boundaries (EN minutes at 150 wpm: I.6+I.7[1-3] 44, I.7[4-]+I.8 45, II.2+II.3[1-2] 45, II.3[3-] 43, II.4+II.5[1-7] 53, II.5[8-]+II.6 55, II.8+II.9[1] 44, II.9[2-]+II.10 44).
EP = [("I.0", "I.1", None, None, None), ("I.2", "I.2", None, None, None), ("I.3", "I.3", None, None, None), ("I.4", "I.4", None, None, None), ("I.5", "I.5", None, None, None),
      ("I.6", "I.7", None, 3, None), ("I.7", "I.8", 4, None, None), ("I.9", "I.9", None, None, None), ("I.10", "I.10", None, None, None), ("I.11", "I.11", None, None, None),
      ("II.1", "II.1", None, None, None), ("II.2", "II.3", None, 2, None), ("II.3", "II.3", 3, None, None), ("II.4", "II.5", None, 7, None), ("II.5", "II.6", 8, None, "II.6"),
      ("II.7", "II.7", None, None, None), ("II.8", "II.9", None, 1, None), ("II.9", "II.10", 2, None, None)]
_ET = json.load(open("episodes_text.json", encoding="utf-8"))
assert len(_ET) == len(EP)


def chapters(a, b, ru, fp=None):
    i, j = K.index(a), K.index(b)
    out = [[k, 1, f"{k} {(RU if ru else EN)[k]}"] for k in K[i:j + 1]]
    if fp:
        out[0] = [a, fp, f"{a} {(RU if ru else EN)[a]}" + (" (продолжение)" if ru else " (continued)")]
    return out


EPS = []
for (a, b, fp, tp, ta), e in zip(EP, _ET):
    d = {"title": e["title"], "from_part": a, "to_part": b}
    if fp: d["from_paragraph"] = fp
    if tp: d["to_paragraph"] = tp
    d.update({"thumb_art": PART_ART[ta or (a if a != "I.0" else "I.1")], "blurb": e["blurb"], "title_ru": e["title_ru"], "blurb_ru": e["blurb_ru"],
              "chapters": chapters(a, b, False, fp), "chapters_ru": chapters(a, b, True, fp)})
    EPS.append(d)

SUMMARY_EN = "Dostoevsky's memoir-novel of four years in a Siberian convict prison: the barracks, the fetters, the men, the hospital, the tales and the dream of freedom."
DESC_EN = ("Notes from the House of the Dead (1860-62) is Fyodor Dostoevsky's account of his own years in the Omsk fortress prison, told through a fictional narrator, the nobleman Alexander Petrovich Goryanchikov, who has served ten years "
           "for killing his wife. Behind the stockade two hundred and fifty men live in two wooden barracks, shaven, branded, in irons: murderers by chance and by trade, brigands, vagrants, soldiers, Poles, Tatars, a Jewish jeweller, "
           "a boy who killed for love, a Major who beats for sport. Dostoevsky shows what penal servitude does to men and what it cannot do: the money, the vodka and the gambling, the Christmas feast and the theatre, the baths, "
           "the hospital with its flogged and dying, the animals, the tales told in the night, the friendship of the convict Petrov, the hatred of the nobleman and the strange tenderness. A book of cruelty, humour, human variety and, "
           "at the end, freedom. In two parts: Introduction, eleven chapters and ten chapters, with the English translation made for this edition, a full cast of voices and a picture for every scene. "
           "Mature themes: corporal punishment, accounts of murder, hospital and death scenes, prison violence.")
DESC_RU = ("«Записки из Мёртвого дома» (1860-1862) - рассказ Фёдора Достоевского о годах, проведённых им в омском остроге, от лица вымышленного героя, дворянина Александра Петровича Горянчикова, отбывшего десять лет за убийство жены. "
           "За палисадом в двух деревянных казармах живут двести пятьдесят человек: бритые, клеймёные, в кандалах; убийцы невзначай и по ремеслу, разбойники, бродяги, солдаты, поляки, татары, еврей-ювелир, "
           "юноша, убивший из любви, майор, который бьёт для потехи. Достоевский показывает, что делает с человеком каторга и чего она сделать не может: деньги, водка и майдан, рождественский пир и театр, баня, "
           "госпиталь с наказанными и умирающими, животные, рассказы по ночам, дружба арестанта Петрова, ненависть к дворянину и странная нежность. Книга о жестокости, юморе, человеческом разнообразии и, "
           "в конце, о свободе. Две части: введение, одиннадцать и десять глав; английский перевод, сделанный для этого издания, полный состав голосов и картина к каждой сцене. "
           "Тема для взрослых: телесные наказания, рассказы об убийствах, больница и смерть, насилие в тюрьме.")

B = {
    "slug": "notes-from-the-house-of-the-dead", "prefix": "Notes_from_the_House_of_the_Dead", "lang": "en", "title": "Notes from the House of the Dead", "author": "Fyodor Dostoevsky", "author_ru": "Фёдор Достоевский",
    "year": 1862, "title_original": "Записки из Мёртвого дома",
    "publication_note": "written 1860-1862; first published in the newspaper «Русский мир» (1860-61) and in the magazine «Время» (1861-62)",
    "source_note": SRC_EN, "translated_from": "the Russian original", "parts": K, "names": EN, "art": {k: PART_ART[k] for k in K}, "figures": FIGURES, "scenes": scenes,
    "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": gl, "thumb_art": PART_ART["I.1"], "thumb_position": "50% 45%", "thumb_sub": "FULL-CAST AUDIOBOOK", "cover_bg": ["#1f2a44", "#8a7a9a"],
    "summary": SUMMARY_EN, "site_description": DESC_EN,
    "tags": ["Dostoevsky", "Fyodor Dostoevsky", "Notes from the House of the Dead", "The House of the Dead", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "public domain", "English audiobook", "Siberia", "prison"],
    "hashtags": "#Dostoevsky #HouseOfTheDead #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": EPS,
    "ru": {"title": "Записки из Мёртвого дома", "author": "Фёдор Достоевский", "names": RU,
           "note": "1860-1862. Издание для чтения с оригинальными иллюстрациями.", "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
           "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
           "description": DESC_RU, "thumb_sub": "АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Достоевский #ЗапискиИзМёртвогоДома #аудиокнига #русскаяклассика #общественноедостояние",
           "tags": ["Достоевский", "Фёдор Достоевский", "Записки из Мёртвого дома", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "слушать книгу", "каторга"]},
}
used = {s["art"] for s in scenes}
assert used <= set(NAMES), used - set(NAMES)
assert set(B["art"].values()) <= set(NAMES) and {f["art"] for f in FIGURES} <= set(NAMES)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGURES), "figures,", len(gl), "glossary entries,", len(EPS), "episodes")

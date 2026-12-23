#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py); picture names, record pictures and print figures from make_art.py (art_1..art_8.py); record titles from tr/titles_*.txt.
The novel has 40 records (записи); the keys are "1" ... "40"."""
import glob, json, re
from make_art import NAMES, PART_ART, FIGURES

src = json.load(open("source_clean.json", encoding="utf-8"))
K = [x["part"] for x in src]
SMALL = {"a", "an", "the", "of", "with", "in", "on", "and", "to", "for", "from", "at", "by", "or", "is", "if", "not", "it", "do"}; SMALL.discard("it")


def tc(t):
    out = []
    for s in re.split(r"(?<=[.?!”]) +", t.strip()):
        ws = s.split(" ")
        r = []
        for i, w in enumerate(ws):
            core = re.sub(r"^[“\"‘(…]+", "", w)
            if i > 0 and core.lower().strip(".,;:!?”’)") in SMALL:
                r.append(w.lower() if core[:1].isupper() and not w.startswith(("I ", "I’", "I,")) and core.strip(".,;:!?”’)") != "I" else w)
            else:
                m = re.match(r"^([“\"‘(…]*)(.)(.*)$", w)
                r.append(m.group(1) + m.group(2).upper() + m.group(3) if m else w)
        out.append(" ".join(r))
    return " ".join(out).rstrip()


EN, RU = {}, {}
RUT = {}
for l in open("tr/titles_ru.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        RUT[a] = b
for f in sorted(glob.glob("tr/titles_0*.txt")):
    for l in open(f, encoding="utf-8").read().split("\n"):
        p = [x.strip() for x in l.split("|")]
        if len(p) == 3 and p[0] in K:
            EN[p[0]] = tc(p[1]); RU[p[0]] = RUT[p[0]]
assert set(EN) == set(K), set(K) - set(EN)

SRC_EN = ("Russian text from ru.wikisource.org (E. I. Zamyatin, Collected Works in 5 volumes, Moscow: Russkaya Kniga, 2003, vol. 2, in modern spelling, proofread by the Wikisource community), compared word for word "
          "with az.lib.ru; the differences between the two copies are left as published, and only plain scanning errors are corrected, six in all, each restoring a word and none removing one. The novel has "
          "forty records (записи), marked here 1 to 40; the author's own footnotes are kept, each as a short paragraph after the paragraph it belongs to. The English translation was made for this edition, paragraph for paragraph; "
          "Latin phrases are kept as written and explained in the notes.")
SRC_RU = ("Текст по русской Викитеке (Е. И. Замятин, Собрание сочинений в 5 т., М.: Русская книга, 2003, т. 2, современная орфография, вычитан сообществом Викитеки), сверенный слово в слово с az.lib.ru; "
          "расхождения между двумя копиями оставлены как опубликованы, исправлены только явные ошибки распознавания, всего шесть, и каждая восстанавливает слово, ни одно не удалено. В романе сорок записей, "
          "здесь они обозначены цифрами 1-40; авторские сноски сохранены, каждая отдельным коротким абзацем после того абзаца, к которому относится. Английский перевод сделан для этого издания, абзац за абзацем; "
          "латинские выражения оставлены как в оригинале и объяснены в примечаниях.")


def human(n): return re.sub(r"^\d+_", "", n).replace("_", " ")
ALT = {n: "Illustration: " + human(n) for n in NAMES}
scenes = json.load(open("scenes.json"))
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in NAMES}
FX = {}
for n in NAMES:
    h = human(n)
    if re.search(r"\brain|storm|downpour", h): FX[n] = "rain"
    if re.search(r"candle|lamp|night|fire|flame", h): FX[n] = "flicker"

gl = []
for l in open("glossary_all.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        if a: gl.append([a, b])

_ET = json.load(open("episodes_text.json", encoding="utf-8"))
CUTS = [("1", "6"), ("7", "11"), ("12", "17"), ("18", "23"), ("24", "28"), ("29", "34"), ("35", "40")]
assert len(_ET) == len(CUTS)
EPS = []
for (a, b), e in zip(CUTS, _ET):
    i, j = K.index(a), K.index(b)
    EPS.append({"title": e["title"], "from_part": a, "to_part": b, "thumb_art": PART_ART[a], "blurb": e["blurb"], "title_ru": e["title_ru"], "blurb_ru": e["blurb_ru"],
                "chapters": [[k, 1, f"Record {k} · {EN[k]}"] for k in K[i:j + 1]], "chapters_ru": [[k, 1, f"Запись {k} · {RU[k]}"] for k in K[i:j + 1]]})

# print figures: at most two in one record, spaced apart
figs, per = [], {}
for f in FIGURES:
    c = [x for x in figs if x["part"] == f["part"]]
    if len(c) >= 2 or any(abs(x["after"] - f["after"]) < 8 for x in c): continue
    figs.append(f)

SUMMARY_EN = "Zamyatin's 1920 novel of the One State: D-503, builder of the spaceship INTEGRAL, keeps a diary in a glass city where everyone is a number, until a woman, I-330, shows him that he has a soul."
DESC_EN = ("In the glass city of the One State, six centuries after the Two Hundred Years' War, nobody has a name. Everyone is a number, wears the same unif, walks in rows of four, and lives by the Table of Hours: "
           "even sex is booked by pink tickets. D-503, a mathematician, is building the INTEGRAL, a spaceship meant to carry the State's perfect happiness to other planets, and has begun a diary for its unknown inhabitants. "
           "Then he meets I-330, who laughs at the wrong places, and the sealed arithmetic of his life breaks: he starts to dream, to lie, to love, to suffer. "
           "Yevgeny Zamyatin's We (written 1920-21) is the first great anti-utopia, the book behind Brave New World and Nineteen Eighty-Four, and a masterpiece of Russian modernist prose: broken, rhythmic, geometric, feverish. "
           "Forty records in seven episodes, an English translation made for this edition, a full cast of voices and a picture for every scene.")
DESC_RU = ("В стеклянном городе Единого Государства, спустя шесть веков после Двухсотлетней войны, ни у кого нет имени. Все нумера, все в одинаковых юнифах, ходят рядами по четыре и живут по Часовой Скрижали: "
           "даже любовь расписана по розовым талонам. Математик Д-503 строит «Интеграл», космический корабль, который понесёт совершенное счастье Государства на другие планеты, и начинает дневник для его неведомых жителей. "
           "Потом он встречает I-330, которая смеётся не там, где надо, и запечатанная арифметика его жизни ломается: он начинает видеть сны, лгать, любить, страдать. "
           "«Мы» Евгения Замятина (1920-21) - первая великая антиутопия, книга, из которой выросли «О дивный новый мир» и «1984», шедевр русской модернистской прозы: рваной, ритмичной, геометрической, лихорадочной. "
           "Сорок записей в семи эпизодах, английский перевод для этого издания, полный состав голосов и картина к каждой сцене.")

B = {
    "slug": "we", "prefix": "We", "lang": "en", "title": "We", "author": "Yevgeny Zamyatin", "author_ru": "Евгений Замятин", "year": 1920, "title_original": "Мы",
    "publication_note": "a novel in forty records, written in 1920-21; first published in English in 1924 (New York), in Russian in 1927 (Prague, abridged) and in full in 1952 (New York)",
    "source_note": SRC_EN, "translated_from": "the Russian original", "parts": K, "names": EN, "art": {k: PART_ART[k] for k in PART_ART}, "figures": figs, "scenes": scenes,
    "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": gl, "thumb_art": PART_ART["1"], "thumb_position": "50% 45%", "thumb_sub": "A NOVEL<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#0b2252", "#6aa8dc"],
    "summary": SUMMARY_EN, "site_description": DESC_EN,
    "tags": ["Zamyatin", "Yevgeny Zamyatin", "We", "audiobook", "full cast audiobook", "dystopia", "science fiction", "Russian literature", "classic literature", "novel", "public domain", "English audiobook", "anti-utopia"],
    "hashtags": "#Zamyatin #We #audiobook #dystopia #classicliterature #russianliterature #publicdomain",
    "episodes": EPS,
    "ru": {"title": "Мы", "author": "Евгений Замятин", "names": RU,
           "note": "Роман 1920 года. Издание для чтения с оригинальными иллюстрациями.", "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
           "small": "Текст находится в общественном достоянии. Названия записей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
           "description": DESC_RU, "thumb_sub": "РОМАН<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Замятин #Мы #аудиокнига #антиутопия #русскаяклассика #общественноедостояние",
           "tags": ["Замятин", "Евгений Замятин", "Мы", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "антиутопия", "русская классика", "роман", "слушать книгу"]},
}
used = {s["art"] for s in scenes}
assert used == set(NAMES), used ^ set(NAMES)
assert set(B["art"].values()) <= used and {f["art"] for f in figs} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(figs), "figures,", len(gl), "glossary entries,", len(EPS), "episodes")

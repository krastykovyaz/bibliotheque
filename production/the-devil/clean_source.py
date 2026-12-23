#!/usr/bin/env python3
"""raw/wikisource_devil.wiki (ru.wikisource.org, «Дьявол (Толстой)», one page, chapters I-XXI and the variant of the ending; Wikisource's source is az.lib.ru/t/tolstoj_lew_nikolaewich/text_0140.shtml,
= Л. Н. Толстой, Собрание сочинений в 22 т., М., Художественная литература, 1982, т. 12) -> source_clean.json.
Compared word for word with raw/lib_ru_devil.html (az.lib.ru, cp1251) by compare_source.py. Both copies carry scanning errors; each difference was decided by the sense (list below).
Text version: the published text of 1911 («Посмертные художественные произведения», т. 1): chapters I-XXI, the main ending (the suicide) in XXI, dated "19 ноября 1889. Ясная Поляна".
The second ending (the murder of Stepanida, written April-May 1890; in the editions "Вариант конца повести «Дьявол»", replacing XXI from «…сказал он себе») is the last part "XXI-B".
The epigraph (Matthew 5:28-30) is the first line of part I, marked "§ "; the date line closes XXI, marked "§ ". Chapters keep Tolstoy's numbering I-XXI.
Left out: the editors' bracketed notes "[В дальнейшем вместо фамилии Печников фамилия Пчельников]" (ch. XIV) and "[С этого места начинается вариант конца повести]" (ch. XX, after «Потому что так жить нельзя»:
the second ending branches off there).
Fixes (the only ones; W = Wikisource, L = lib.ru):"""
import json, re

FIXES = [  # (wrong in W, right)  each must occur exactly once
    ("Данила стоял в дверях; и молча", "Данила стоял в дверях и молча"),   # W stray semicolon
    ("как же ты.,. —", "как же ты… —"),                                      # W scan error
    ("А Михаила намедни", "А Михайла намедни"),                              # L; W normalised the peasant form (cf. Михайла/Михайлы elsewhere)
    ("Да а то, говорю", "Да и то, говорю"),                                  # W scan error
    ("Пожалуйста, пожалуйста, но берите вы ее", "Пожалуйста, пожалуйста, не берите вы ее"),   # W scan error (sense)
    ("сказать Василию Николаевичу", "сказать Василью Николаевичу"),          # L; Tolstoy's Василью elsewhere
    ("привлекательности, а именно от этого то", "привлекательности, и именно от этого то"),   # L (sense)
    ("которое дает работу, по прямым влиянием", "которое дает работу, но прямым влиянием"),   # W scan error
    ("позор а жить с ней", "позор и жить с ней"),                           # W scan error
    ("их, «Или, может быть", "их. «Или, может быть"),                        # W scan error
    ("не поедет в Москву, Он знал", "не поедет в Москву. Он знал"),          # W scan error
    ("сказал дядюшка, — Поедемте-ка", "сказал дядюшка. — Поедемте-ка"),      # W scan error
]
SUBS = [   # (regex or plain, replacement, expected count)
    ("Шеня", "Женя", 1), ("чтобы но видать", "чтобы не видать", 1), ("но зто продолжалось", "но это продолжалось", 1), ("Барьшя", "Барыня", 1), ("Пчелышковых", "Пчельниковых", 1), ("Стенаниду", "Степаниду", 1), ("Зпаю", "Знаю", 1), ("oн решил", "он решил", 1),
    ("после обода, Лиза", "после обеда, Лиза", 1), ("один Лиза, Евгений", "одни Лиза, Евгений", 1), ("а нарядных платьях", "в нарядных платьях", 1),
    ("в нос с носом он", "и нос с носом он", 1), ("противу показания", "противупоказания", 1),
]
ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI"]
EPIGRAPH = ("А я говорю вам, что всякий, кто смотрит на женщину с вожделением, уже прелюбодействовал с нею в сердце своем. Если же правый глаз твой соблазняет тебя, вырви его и брось от себя, "
            "ибо лучше для тебя, чтобы погиб один из членов твоих, а не все тело твое было ввержено в геенну. И если правая твоя рука соблазняет тебя, отсеки ее и брось от себя, "
            "ибо лучше для тебя, чтобы погиб один из членов твоих, а не все тело твое было ввержено в геенну. (Матфея V, 28, 29, 30)")


def paras(t):
    t = re.sub(r" \[(?:В дальнейшем вместо фамилии|С этого места начинается вариант)[^\]]*\]", "", t)      # the two editors' notes (in lib.ru in italics), see the docstring
    t = re.sub(r"\[\[Категория:[^\]]*\]\]|\[\[(?:en|fr):[^\]]*\]\]", "", t)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t).replace("&nbsp;", " ")
    t = t.replace("́", "")
    out = [re.sub(r"\s+", " ", p).strip() for p in t.split("\n")]
    return [p for p in out if p]


raw = open("raw/wikisource_devil.wiki", encoding="utf-8").read()
body = raw.split("=== I ===", 1)[1]
heads = re.findall(r"\n=== ([^=]+?) ===\n", "\n=== I ===\n" + body)
chunks = re.split(r"\n=== [^=]+? ===\n", "\n=== I ===\n" + body)[1:]
assert heads[:21] == ROM and len(heads) == 22 and "ВАРИАНТ" in heads[21], heads
txt = {h: paras(c) for h, c in zip(heads, chunks)}
fixlog = []
for w, r in FIXES:
    if r:
        n = sum(p.count(w) for ps in txt.values() for p in ps)
        assert n == 1, (w, n)
        txt = {k: [p.replace(w, r) for p in ps] for k, ps in txt.items()}
        fixlog.append((w, r))
for w, r, c in SUBS:
    n = sum(p.count(w) for ps in txt.values() for p in ps)
    assert n == c, (w, n)
    txt = {k: [p.replace(w, r) for p in ps] for k, ps in txt.items()}
    if w != r:
        fixlog.append((w, r))
assert txt["XX"][1].startswith('"Да, вот и перервал')
txt["XX"][1] = "«" + txt["XX"][1][1:]       # an ASCII quote opens the monologue (never closed in the print either): same mark as everywhere else
fixlog.append(('"Да, вот и перервал', '«Да, вот и перервал'))
parts = []
for i, r in enumerate(ROM):
    ps = txt[r]
    if i == 0:
        ps = ["§ " + EPIGRAPH] + ps
    if r == "XXI":
        assert ps[-1].startswith("19 ноября 1889"), ps[-1]
        ps[-1] = "§ " + ps[-1]
    parts.append({"part": r, "paragraphs": ps})
parts.append({"part": "XXI-B", "paragraphs": txt[heads[21]]})
bad = [(x["part"], p[:60]) for x in parts for p in x["paragraphs"] if re.search(r"[{}<>|\[\]]", p)]
assert not bad, bad
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words;", len(fixlog), "fixes")
for w, r in fixlog:
    print("  ", w, "->", r)
